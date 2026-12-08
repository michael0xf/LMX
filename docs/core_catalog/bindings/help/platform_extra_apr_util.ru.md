# platform_extra:apr_util — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0; включённые уведомления разрешительных лицензий сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a9549b41b334e9a4"></a>
## `apr_base64_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_dst` | `@char` | string назначения для обычного текста |
| `coded_src` | `const_char_ptr` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )
```

Декодировать string в обычный текст

**Результат:** длина простой текстовой string

**Форма вызова [`apr_base64_decode`](../document.lm2#L583):**

```lm2
document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-145)

Источник: [apr_base64.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L91) · [apr_base64.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_998d539a33ca6761"></a>
## `apr_base64_decode_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_dst` | `@uchar` | string назначения для обычного текста |
| `coded_src` | `const_char_ptr` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )
```

Декодируйте string EBCDIC в обычный текст.

**Результат:** длина простой текстовой string

**Форма вызова [`apr_base64_decode_binary`](../document.lm2#L629):**

```lm2
document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-165)

Источник: [apr_base64.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L99) · [apr_base64.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_00006c3595fd9839"></a>
## `apr_base64_decode_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_src` | `const_char_ptr` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )
```

Определите максимальную длину buffer, необходимую для декодирования простой текстовой string с учетом закодированной string.

**Результат:** максимальная требуемая длина buffer для простой текстовой string

**Форма вызова [`apr_base64_decode_len`](../document.lm2#L557):**

```lm2
document\binary\apr_util\base64_decode_len(input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-132)

Источник: [apr_base64.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L83) · [apr_base64.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_becddb92e2c387dc"></a>
## `apr_base64_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_dst` | `@char` | string назначения для закодированной string. |
| `plain_src` | `const_char_ptr` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )
```

Закодируйте текстовую string, используя кодировку base64.

**Результат:** длина закодированной string

**Форма вызова [`apr_base64_encode`](../document.lm2#L599):**

```lm2
document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-216)

Источник: [apr_base64.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L62) · [apr_base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbd6edc84e2fb2f8"></a>
## `apr_base64_encode_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_dst` | `@char` | string назначения для закодированной string. |
| `plain_src` | `const_uchar_ptr` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )
```

Закодируйте string EBCDIC, используя кодировку base64.

**Результат:** длина закодированной string

**Форма вызова [`apr_base64_encode_binary`](../document.lm2#L615):**

```lm2
document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-257)

Источник: [apr_base64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L72) · [apr_base64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4995926417c4fdcd"></a>
## `apr_base64_encode_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `int` | длина незакодированной string. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_len ( int len )
```

Учитывая длину незакодированной string, получите длину закодированной string.

**Результат:** длина string после ее кодирования, включая завершающий \0

**Форма вызова [`apr_base64_encode_len`](../document.lm2#L569):**

```lm2
document\binary\apr_util\base64_encode_len(input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_base64.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-209)

Источник: [apr_base64.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L53) · [apr_base64.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5046a88d088390b0"></a>
## `apr_bcrypt_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pw` | `const_char_ptr` | Текст пароля для формирования парольного хеша bcrypt. † |
| `count` | `uint` | Стоимость кодирования, возможные значения от 4 до 31. |
| `salt` | `const_uchar_ptr` | pointer на двоичные данные, которые будут использоваться в качестве соли для кодирования. |
| `salt_len` | `apr_size_t` | Размер данных соли (должен быть >= 16) |
| `out` | `@char` | string для хранения закодированного пароля. |
| `out_len` | `apr_size_t` | Размер buffer результатов (должен быть >= 61) |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )
```

Зашифруйте пароль с помощью алгоритма bcrypt

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_bcrypt_encode`](../hash.lm2#L154):**

```lm2
hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_passwd.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-302)

Источник: [apr_md5.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L142) · [apr_md5.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_189a4962e07b8dbe"></a>
## `apr_brigade_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Бригада ведер для уборки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_cleanup ( void * data )
```

опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_cleanup`](../seq.lm2#L1966):**

```lm2
seq\apr_util\brigade_cleanup(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-37)

Источник: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0617cc82c392d856"></a>
## `apr_brigade_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для связи с бригадой.  Данные не выделяются из пула, но регистрируется очистка. |
| `list` | `@apr_bucket_alloc_t` | allocator сегментов, который нужно использовать |

**Тип результата LMX:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_create ( apr_pool_t * p , apr_bucket_alloc_t * list )
```

Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

**Результат:** Бригада пустых ведер

**Форма вызова [`apr_brigade_create`](../seq.lm2#L1772):**

```lm2
seq\apr_util\brigade_create(input_p input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-56)

Источник: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_447e3fcca0986361"></a>
## `apr_brigade_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер для уничтожения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_destroy ( apr_bucket_brigade * b )
```

уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_destroy`](../seq.lm2#L2067):**

```lm2
seq\apr_util\brigade_destroy(input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-50)

Источник: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e491dc485252c07"></a>
## `apr_brigade_flatten`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | Бригада ведер для создания char* из |
| `c` | `@char` | char* для записи. |
| `len` | `@apr_size_t` | Максимальная длина array char. В ответ это фактическая длина array char. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_flatten ( apr_bucket_brigade * bb , char * c , apr_size_t * len )
```

Возьмите бригаду ведра и сохраните данные в плоском char*.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_flatten`](../seq.lm2#L1442):**

```lm2
seq\apr_util\brigade_flatten(input_bb input_c input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-223)

Источник: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1bc42ae65b22cf34"></a>
## `apr_brigade_insert_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | бригада для включения в |
| `f` | `@apr_file_t` | файл для вставки |
| `start` | `apr_off_t` | offset начала сегмента |
| `len` | `apr_off_t` | длина сегмента файла для вставки |
| `p` | `@apr_pool_t` | пул, из которого выделяются файловые сегменты |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_brigade_insert_file ( apr_bucket_brigade * bb , apr_file_t * f , apr_off_t start , apr_off_t len , apr_pool_t * p )
```

Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

**Результат:** последнее ведро вставлено

**Форма вызова [`apr_brigade_insert_file`](../seq.lm2#L1426):**

```lm2
seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-717)

Источник: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_94d289b68256a79d"></a>
## `apr_brigade_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | Бригада для расчета длины |
| `read_all` | `int` | Чтение сегментов неизвестной длины для принудительного определения размера |
| `length` | `@apr_off_t` | Возвращает длину бригады (до конца или до ошибки чтения сегмента) или -1, если в бригаде есть сегменты неопределенной длины, а read_all — 0. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_length ( apr_bucket_brigade * bb , int read_all , apr_off_t * length )
```

Возвращает общую длину бригады.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_length`](../seq.lm2#L1353):**

```lm2
seq\apr_util\brigade_length(input_bb input_read_all input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-190)

Источник: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef131b778bbf9bd"></a>
## `apr_brigade_partition`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада по разделу |
| `point` | `apr_off_t` | offset, по которому можно разделить бригаду |
| `after_point` | `@@apr_bucket` | Возвращает pointer на первый сегмент после раздела |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_partition ( apr_bucket_brigade * b , apr_off_t point , apr_bucket * * after_point )
```

Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

**Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

**Форма вызова [`apr_brigade_partition`](../seq.lm2#L1337):**

```lm2
seq\apr_util\brigade_partition(input_b input_point input_after_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-104)

Источник: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4017f4a198db6b8e"></a>
## `apr_brigade_pflatten`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | Бригада ведер для создания array char из |
| `c` | `@@char` | По возвращении выделенный array char |
| `len` | `@apr_size_t` | Возвращается длина array char. |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделена string. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_pflatten ( apr_bucket_brigade * bb , char * * c , apr_size_t * len , apr_pool_t * pool )
```

Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_pflatten`](../seq.lm2#L1459):**

```lm2
seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-270)

Источник: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14bed5b213762021"></a>
## `apr_brigade_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `fmt` | `const_char_ptr` | format string для записи |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_printf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , ... ) __attribute__ ( ( format ( printf , 4 , 5 ) ) )
```

Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

**Результат:** APR_SUCCESS или error code

**Форма вызова `apr_brigade_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_brigade.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-639)

Источник: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16d79b2ed9bfbb43"></a>
## `apr_brigade_putc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `c` | `const_char` | Персонаж, которого нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_putc ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char c )
```

Эта function записывает символ в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_putc`](../seq.lm2#L1222):**

```lm2
seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-432)

Источник: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29fbe6564f9a7346"></a>
## `apr_brigade_puts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `str` | `const_char_ptr` | string, которую нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_puts ( apr_bucket_brigade * bb , apr_brigade_flush flush , void * ctx , const char * str )
```

Эта function записывает string в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_puts`](../seq.lm2#L1240):**

```lm2
seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-619)

Источник: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_930c0b1f076e2e2e"></a>
## `apr_brigade_putstrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_putstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , ... )
```

Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

**Результат:** APR_SUCCESS или error code

**Форма вызова `apr_brigade_putstrs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_brigade.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-626)

Источник: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b96fa0f5966f6f"></a>
## `apr_brigade_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада раскололась |
| `e` | `@apr_bucket` | Первое ведро, которое нужно переместить |

**Тип результата LMX:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split ( apr_bucket_brigade * b , apr_bucket * e )
```

Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

**Результат:** Новая бригада

предупреждение: обратите внимание, что эта function всегда выделяет новую бригаду, поэтому следует тщательно учитывать потребление memory.

**Форма вызова [`apr_brigade_split`](../seq.lm2#L1368):**

```lm2
seq\apr_util\brigade_split(input_b input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-98)

Источник: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_295c5b2a8dee77da"></a>
## `apr_brigade_split_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада раскололась |
| `e` | `@apr_bucket` | Первое ведро, которое нужно переместить |
| `a` | `@apr_bucket_brigade` | Бригада, которую следует использовать для получения результата, или NULL, если должна быть создана новая бригада. Бригада `a` будет очищена, если она не пуста. |

**Тип результата LMX:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split_ex ( apr_bucket_brigade * b , apr_bucket * e , apr_bucket_brigade * a )
```

Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

**Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

предупреждение: обратите внимание, что эта function выделяет новую бригаду, если `a` равен NULL, поэтому следует тщательно учитывать потребление memory.

**Форма вызова [`apr_brigade_split_ex`](../seq.lm2#L1405):**

```lm2
seq\apr_util\brigade_split_ex(input_b input_e input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-71)

Источник: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_af1b891db5d65d5e"></a>
## `apr_brigade_split_line`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bbOut` | `@apr_bucket_brigade` | Бригада ведер, к которой будет добавлена строка LF. |
| `bbIn` | `@apr_bucket_brigade` | Входная бригада для поиска LF-линии. |
| `block` | `apr_read_type_e` | Режим блокировки, который будет использоваться для разделения линии. |
| `maxbytes` | `apr_off_t` | Максимальное количество byte для чтения.  Если такое количество byte отображается без LF, бригада будет содержать неполную строку. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_split_line ( apr_bucket_brigade * bbOut , apr_bucket_brigade * bbIn , apr_read_type_e block , apr_off_t maxbytes )
```

Разделите бригаду, чтобы она представляла одну линию LF.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_split_line`](../seq.lm2#L1386):**

```lm2
seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-306)

Источник: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3a9458a92a269002"></a>
## `apr_brigade_to_iovec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер для создания iovec из |
| `vec` | `@struct_iovec` | Iovec для создания |
| `nvec` | `@int` | Количество элементов в файле iovec. В ответ это количество фактически заполненных элементов iovec. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_to_iovec ( apr_bucket_brigade * b , struct iovec * vec , int * nvec )
```

Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_to_iovec`](../seq.lm2#L1476):**

```lm2
seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-364)

Источник: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e6e791eab13941b"></a>
## `apr_brigade_vprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `fmt` | `const_char_ptr` | format string для записи |
| `va` | `va_list` | argument для заполнения format |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vprintf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , va_list va )
```

Вычислите printf и поместите полученную string в конец бригады сегментов.

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_vprintf`](../seq.lm2#L1280):**

```lm2
seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-687)

Источник: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c258f019b916cec6"></a>
## `apr_brigade_vputstrs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `va` | `va_list` | Список string для добавления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vputstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , va_list va )
```

Эта function записывает список string в бригаду ведер.

**Результат:** APR_SUCCESS или error code.

**Форма вызова [`apr_brigade_vputstrs`](../seq.lm2#L1318):**

```lm2
seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-399)

Источник: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e51269f3b37d21a"></a>
## `apr_brigade_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `str` | `const_char_ptr` | string, которую нужно добавить |
| `nbyte` | `apr_size_t` | Количество byte для записи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_write ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * str , apr_size_t nbyte )
```

Эта function записывает string в бригаду ведер.

function apr_brigade_write пытается эффективно обрабатывать сегменты heap. Независимо от объема данных, хранящихся в сегменте heap, сегменты heap имеют фиксированный размер, что способствует их повторному использованию.

Если предпринята попытка записать string в бригаду, которая уже заканчивается heap, эта function попытается упаковать string в оставшееся пространство в предыдущей heap, прежде чем выделить новую heap.

Эта function всегда возвращает APR_SUCCESS, если только не передана function сброса, и в этом случае будет возвращено return value function сброса, если оно используется.

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_write`](../seq.lm2#L1260):**

```lm2
seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-439)

Источник: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eb1f1773734938e"></a>
## `apr_brigade_writev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `vec` | `@const_struct_iovec` | Добавляемые string (адрес плюс длина для каждой) |
| `nvec` | `apr_size_t` | Количество записей в iovec |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_writev ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const struct iovec * vec , apr_size_t nvec )
```

Эта function записывает несколько string в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_writev`](../seq.lm2#L1300):**

```lm2
seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_brigade.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-498)

Источник: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa38629d5d1b489"></a>
## `apr_bucket_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `apr_size_t` | Сумма для выделения. |
| `list` | `@apr_bucket_alloc_t` | allocator, из которого выделяется memory. |

**Тип результата LMX:** `@`.

```c
APU_DECLARE_NONSTD ( void * ) apr_bucket_alloc ( apr_size_t size , apr_bucket_alloc_t * list )
```

Выделите memory для использования сегментами.

**Нативный результат:** `void *`.

**Форма вызова [`apr_bucket_alloc`](../seq.lm2#L1072):**

```lm2
seq\apr_util\bucket_alloc(input_size input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-156)

Источник: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c12bf88b69b8a5"></a>
## `apr_bucket_alloc_aligned_floor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | allocator, из которого будет выделена memory. |
| `size` | `apr_size_t` | Запрошенный размер. |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE_NONSTD ( apr_size_t ) apr_bucket_alloc_aligned_floor ( apr_bucket_alloc_t * list , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

**Результат:** Соответствующий размер с выравниванием/настилом.

**Форма вызова [`apr_bucket_alloc_aligned_floor`](../seq.lm2#L1151):**

```lm2
seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-125)

Источник: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_495c547084212257"></a>
## `apr_bucket_alloc_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Базовый apr_allocator_t этого пула используется для выделения memory для allocator сегментов.  Когда пул уничтожается, процедура очистки allocator сегментов освобождает всю выделенную из него memory. |

**Тип результата LMX:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create ( apr_pool_t * p )
```

Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

**Нативный результат:** `apr_bucket_alloc_t *`.

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

**Форма вызова [`apr_bucket_alloc_create`](../seq.lm2#L2082):**

```lm2
seq\apr_util\bucket_alloc_create(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-63)

Источник: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fcd663738e803ff"></a>
## `apr_bucket_alloc_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | Этот apr_allocator_t используется для выделения как allocator сегментов, так и всей memory, выделяемой allocator сегментов.  Вызывающая сторона несет ответственность за уничтожение allocator сегментов и apr_allocator_t — никаких автоматических очисток не произойдет. |

**Тип результата LMX:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create_ex ( apr_allocator_t * allocator )
```

Создайте allocator сегментов.

**Нативный результат:** `apr_bucket_alloc_t *`.

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

**Форма вызова [`apr_bucket_alloc_create_ex`](../seq.lm2#L2004):**

```lm2
seq\apr_util\bucket_alloc_create_ex(input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-92)

Источник: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cbe29002b4e8233a"></a>
## `apr_bucket_alloc_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | allocator, который будет уничтожен |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_alloc_destroy ( apr_bucket_alloc_t * list )
```

Уничтожить allocator сегментов.

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_alloc_destroy`](../seq.lm2#L2055):**

```lm2
seq\apr_util\bucket_alloc_destroy(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-112)

Источник: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_465f71e3af48ea5c"></a>
## `apr_bucket_copy_notimpl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@apr_bucket` | Ведро для копирования |
| `c` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_copy_notimpl ( apr_bucket * e , apr_bucket * * c )
```

function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_copy_notimpl`](../seq.lm2#L1701):**

```lm2
seq\apr_util\bucket_copy_notimpl(input_e input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-37)

Источник: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c8accfc0286e9c2e"></a>
## `apr_bucket_destroy_noop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Данные ведра для уничтожения |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_destroy_noop ( void * data )
```

function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_destroy_noop`](../seq.lm2#L1991):**

```lm2
seq\apr_util\bucket_destroy_noop(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-43)

Источник: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b809c9baf30197b2"></a>
## `apr_bucket_eos_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_create ( apr_bucket_alloc_t * list )
```

Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_eos_create`](../seq.lm2#L2038):**

```lm2
seq\apr_util\bucket_eos_create(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_eos.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-37)

Источник: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6f00a40ef700cb3"></a>
## `apr_bucket_eos_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро EOS. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_make ( apr_bucket * b )
```

Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_eos_make`](../seq.lm2#L2017):**

```lm2
seq\apr_util\bucket_eos_make(input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_eos.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-27)

Источник: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ef445fe02ca12a5"></a>
## `apr_bucket_file_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `@apr_file_t` | Файл, который нужно поместить в корзину |
| `offset` | `apr_off_t` | offset, с которого начинаются интересующие данные в файле. |
| `len` | `apr_size_t` | Объем данных в интересующем нас файле |
| `p` | `@apr_pool_t` | Пул, в котором должны создаваться любые необходимые structure при чтении из этой файловой корзины. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_create ( apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p , apr_bucket_alloc_t * list )
```

Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_file_create`](../seq.lm2#L1725):**

```lm2
seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_file.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-174)

Источник: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_958f6e27605bd115"></a>
## `apr_bucket_file_enable_mmap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро |
| `enabled` | `int` | Следует ли включать отображение memory |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_enable_mmap ( apr_bucket * b , int enabled )
```

Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова [`apr_bucket_file_enable_mmap`](../seq.lm2#L1552):**

```lm2
seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_file.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-187)

Источник: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8857cc632d12dd5e"></a>
## `apr_bucket_file_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро FILE. |
| `fd` | `@apr_file_t` | Файл, который нужно поместить в корзину |
| `offset` | `apr_off_t` | offset, с которого начинаются интересующие данные в файле. |
| `len` | `apr_size_t` | Объем данных в интересующем нас файле |
| `p` | `@apr_pool_t` | Пул, в котором должны создаваться любые необходимые structure при чтении из этой файловой корзины. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_make ( apr_bucket * b , apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p )
```

Сделать ведро, переданное в ведре, ссылкой на файл

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_file_make`](../seq.lm2#L1607):**

```lm2
seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_file.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-154)

Источник: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58719e0168f97e21"></a>
## `apr_bucket_file_set_buf_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро |
| `size` | `apr_size_t` | Размер выделенных buffer |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_set_buf_size ( apr_bucket * b , apr_size_t size )
```

Установите размер buffer чтения, выделенного корзиной FILE (по умолчанию — `APR_BUCKET_BUFF_SIZE`). Отображение memory отключено.) Актуально/используется только тогда, когда отображение memory отключено (@см. apr_bucket_file_enable_mmap)

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова [`apr_bucket_file_set_buf_size`](../seq.lm2#L1191):**

```lm2
seq\apr_util\bucket_file_set_buf_size(input_b input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_file.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-199)

Источник: [apr_buckets.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1582) · [apr_buckets.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1592)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16b38b973d744f16"></a>
## `apr_bucket_flush_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_create ( apr_bucket_alloc_t * list )
```

Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_flush_create`](../seq.lm2#L2046):**

```lm2
seq\apr_util\bucket_flush_create(input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_flush.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-37)

Источник: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c852c4c74faf88dd"></a>
## `apr_bucket_flush_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро FLUSH. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_make ( apr_bucket * b )
```

Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_flush_make`](../seq.lm2#L2025):**

```lm2
seq\apr_util\bucket_flush_make(input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_flush.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-27)

Источник: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bd5c5da21d4da640"></a>
## `apr_bucket_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `block` | `@` | Блок memory, который необходимо освободить. |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_free ( void * block )
```

Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_free`](../seq.lm2#L1953):**

```lm2
seq\apr_util\bucket_free(input_block)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_alloc.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-221)

Источник: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bb4b1b2cbd3241ef"></a>
## `apr_bucket_heap_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `apr_bucket_heap_create_free_func_callback` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_create ( const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылаясь на memory в heap. Если вызывающая сторона запрашивает копирование данных, эта function всегда выделяет 4 КБ memory, чтобы в корзину можно было добавить больше данных, не требуя другого выделения. Поэтому не все данные могут быть помещены в корзину. Если копирование не запрошено, сегмент берет на себя ответственность за free()ing memory.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_heap_create`](../seq.lm2#L1093):**

```lm2
seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_heap.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-76)

Источник: [apr_buckets.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1416) · [apr_buckets.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1430)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_28aed4ba2b764747"></a>
## `apr_bucket_heap_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро HEAP. |
| `buf` | `const_char_ptr` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `apr_bucket_heap_make_free_func_callback` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_make ( apr_bucket * b , const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) )
```

Сделать корзину, переданную в корзину, ссылкой на данные heap

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_heap_make`](../seq.lm2#L1520):**

```lm2
seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_heap.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-43)

Источник: [apr_buckets.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1434) · [apr_buckets.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d4bf645cd002b30f"></a>
## `apr_bucket_immortal_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Создайте сегмент, относящийся к долгоживущим данным.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_immortal_create`](../seq.lm2#L1109):**

```lm2
seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-68)

Источник: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4559eed0add1a882"></a>
## `apr_bucket_immortal_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро IMMORTAL. |
| `buf` | `const_char_ptr` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_immortal_make`](../seq.lm2#L1492):**

```lm2
seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-56)

Источник: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa53ccef35c61dcb"></a>
## `apr_bucket_mmap_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@apr_mmap_t` | mmap для вставки в корзину |
| `start` | `apr_off_t` | offset первого byte в mmap, к которому относится этот сегмент. |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_create ( apr_mmap_t * mm , apr_off_t start , apr_size_t length , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылающийся на memory, обработанную mmap().

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_mmap_create`](../seq.lm2#L1757):**

```lm2
seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_mmap.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-90)

Источник: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85dce27e290cab57"></a>
## `apr_bucket_mmap_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро MMAP. |
| `mm` | `@apr_mmap_t` | mmap для вставки в корзину |
| `start` | `apr_off_t` | offset первого byte в mmap, к которому относится этот сегмент. |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_make ( apr_bucket * b , apr_mmap_t * mm , apr_off_t start , apr_size_t length )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_mmap_make`](../seq.lm2#L1625):**

```lm2
seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_mmap.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-71)

Источник: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c6d57eff7fad9ada"></a>
## `apr_bucket_pipe_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thispipe` | `@apr_file_t` | Труба, которую нужно положить в ведро |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_create ( apr_file_t * thispipe , apr_bucket_alloc_t * list )
```

Создайте ведро, ссылаясь на трубу.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pipe_create`](../seq.lm2#L1739):**

```lm2
seq\apr_util\bucket_pipe_create(input_thispipe input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_pipe.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-101)

Источник: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8f805a9c42a84db8"></a>
## `apr_bucket_pipe_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро PIPE. |
| `thispipe` | `@apr_file_t` | Труба, которую нужно положить в ведро |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_make ( apr_bucket * b , apr_file_t * thispipe )
```

Сделать ведро, переданное в ведре, ссылкой на трубу

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pipe_make`](../seq.lm2#L1586):**

```lm2
seq\apr_util\bucket_pipe_make(input_b input_thispipe)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_pipe.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-78)

Источник: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5238a5162854a807"></a>
## `apr_bucket_pool_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `@apr_pool_t` | Пул, из которого была выделена memory |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_create ( const char * buf , apr_size_t length , apr_pool_t * pool , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылающийся на memory, выделенную из пула.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pool_create`](../seq.lm2#L1136):**

```lm2
seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_pool.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-122)

Источник: [apr_buckets.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1447) · [apr_buckets.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1456)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5d399f3896f3f0c7"></a>
## `apr_bucket_pool_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое можно превратить в ведро для бассейна |
| `buf` | `const_char_ptr` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `@apr_pool_t` | Пул, из которого была выделена memory |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_make ( apr_bucket * b , const char * buf , apr_size_t length , apr_pool_t * pool )
```

Сделайте так, чтобы сегмент, переданный в сегменте, ссылался на данные пула

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pool_make`](../seq.lm2#L1538):**

```lm2
seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_pool.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-93)

Источник: [apr_buckets.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1461) · [apr_buckets.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3ee05dd7b792069"></a>
## `apr_bucket_setaside_noop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно отложить |
| `pool` | `@apr_pool_t` | Пул, определяющий желаемое lifetime данных сегмента. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_noop ( apr_bucket * data , apr_pool_t * pool )
```

Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

**Результат:** APR_SUCCESS

**Форма вызова [`apr_bucket_setaside_noop`](../seq.lm2#L1641):**

```lm2
seq\apr_util\bucket_setaside_noop(input_data input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-19)

Источник: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ce9b04c2a1a50a02"></a>
## `apr_bucket_setaside_notimpl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно отложить |
| `pool` | `@apr_pool_t` | Пул, определяющий желаемое lifetime данных сегмента. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_notimpl ( apr_bucket * data , apr_pool_t * pool )
```

function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_setaside_notimpl`](../seq.lm2#L1649):**

```lm2
seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-25)

Источник: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5faa19b502e2fb9e"></a>
## `apr_bucket_shared_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_bucket` | Ведро для копирования |
| `b` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_copy ( apr_bucket * a , apr_bucket * * b )
```

Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_shared_copy`](../seq.lm2#L1678):**

```lm2
seq\apr_util\bucket_shared_copy(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_refcount.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-33)

Источник: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a5966b2f9444a8d4"></a>
## `apr_bucket_shared_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | pointer личных данных из корзины, которую нужно уничтожить. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_bucket_shared_destroy ( void * data )
```

Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

**Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

**Форма вызова [`apr_bucket_shared_destroy`](../seq.lm2#L1979):**

```lm2
seq\apr_util\bucket_shared_destroy(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_refcount.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-44)

Источник: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c55598af80105969"></a>
## `apr_bucket_shared_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Бакет для инициализации |
| `data` | `@` | pointer на частную structure данных со reference count в начале. |
| `start` | `apr_off_t` | Начало данных в сегменте относительно pointer частной базы. |
| `length` | `apr_size_t` | Длина данных в сегменте |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_shared_make ( apr_bucket * b , void * data , apr_off_t start , apr_size_t length )
```

Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_shared_make`](../seq.lm2#L1572):**

```lm2
seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_refcount.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-51)

Источник: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e939898eca2903cd"></a>
## `apr_bucket_shared_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_split ( apr_bucket * b , apr_size_t point )
```

Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_shared_split`](../seq.lm2#L1167):**

```lm2
seq\apr_util\bucket_shared_split(input_b input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_refcount.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-19)

Источник: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa64cb98902e85f4"></a>
## `apr_bucket_simple_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_bucket` | Ведро для копирования |
| `b` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_copy ( apr_bucket * a , apr_bucket * * b )
```

Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_simple_copy`](../seq.lm2#L1688):**

```lm2
seq\apr_util\bucket_simple_copy(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-19)

Источник: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1f341daac9b324bb"></a>
## `apr_bucket_simple_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_split ( apr_bucket * b , apr_size_t point )
```

Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_simple_split`](../seq.lm2#L1177):**

```lm2
seq\apr_util\bucket_simple_split(input_b input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-28)

Источник: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d1cf72281c1fbb59"></a>
## `apr_bucket_socket_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thissock` | `@apr_socket_t` | Розетка для установки в ведро |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_create ( apr_socket_t * thissock , apr_bucket_alloc_t * list )
```

Создайте корзину, ссылаясь на socket.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_socket_create`](../seq.lm2#L1896):**

```lm2
seq\apr_util\bucket_socket_create(input_thissock input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_socket.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-96)

Источник: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d462d986c1b01e75"></a>
## `apr_bucket_socket_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро SOCKET. |
| `thissock` | `@apr_socket_t` | Розетка для установки в ведро |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_make ( apr_bucket * b , apr_socket_t * thissock )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_socket_make`](../seq.lm2#L1663):**

```lm2
seq\apr_util\bucket_socket_make(input_b input_thissock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_socket.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-78)

Источник: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_817c715a5d5d94b8"></a>
## `apr_bucket_split_notimpl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | Место для разделения ведра |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_split_notimpl ( apr_bucket * data , apr_size_t point )
```

function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_split_notimpl`](../seq.lm2#L1204):**

```lm2
seq\apr_util\bucket_split_notimpl(input_data input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-31)

Источник: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_335ccf2dc8107726"></a>
## `apr_bucket_transient_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылаясь на данные в stack.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_transient_create`](../seq.lm2#L1118):**

```lm2
seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-109)

Источник: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_69ec586bff4816db"></a>
## `apr_bucket_transient_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро TRANSIENT. |
| `buf` | `const_char_ptr` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_transient_make`](../seq.lm2#L1501):**

```lm2
seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_buckets_simple.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-98)

Источник: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc907dbef6cca061"></a>
## `apr_crypto_block_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )
```

Очистите context шифрования/дешифрования.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. После очистки context можно использовать повторно, если это необходимо.

**Форма вызова [`apr_crypto_block_cleanup`](../crypto.lm2#L455):**

```lm2
crypto\apr_util\crypto_block_cleanup(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-635)

Источник: [apr_crypto.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L475) · [apr_crypto.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L481)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_569a026a2aa8cecc"></a>
## `apr_crypto_block_decrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `in` | `const_uchar_ptr` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Расшифруйте данные, предоставленные входом, и запишите их на выход.

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_decrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

**Форма вызова [`apr_crypto_block_decrypt`](../crypto.lm2#L403):**

```lm2
crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-598)

Источник: [apr_crypto.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L432) · [apr_crypto.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_468ea2c610d6aff7"></a>
## `apr_crypto_block_decrypt_finish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@uchar` | Адрес buffer, в который будут записываться данные. Этот buffer должен уже существовать, и обычно это тот же buffer, который используется apr_evp_crypt(). См. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Расшифруйте окончательный блок данных, запишите его.

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_decrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_decrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_decrypt_init().

**Форма вызова [`apr_crypto_block_decrypt_finish`](../crypto.lm2#L432):**

```lm2
crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-623)

Источник: [apr_crypto.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L454) · [apr_crypto.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L472)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35829cc15b231c92"></a>
## `apr_crypto_block_decrypt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | Возвращен context блока, см. примечание. |
| `blockSize` | `@apr_size_t` | Размер блока шифра. |
| `iv` | `const_uchar_ptr` | Необязательный вектор инициализации. |
| `key` | `@const_apr_crypto_key_t` | Ключевая structure для использования. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )
```

Инициализируйте context для расшифровки произвольных данных с использованием заданного ключа.

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

**Форма вызова [`apr_crypto_block_decrypt_init`](../crypto.lm2#L234):**

```lm2
crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-573)

Источник: [apr_crypto.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L415) · [apr_crypto.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_241950f06d7beae7"></a>
## `apr_crypto_block_encrypt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `in` | `const_uchar_ptr` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Зашифруйте данные, предоставленные на входе, и запишите их на выход.

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_encrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

**Форма вызова [`apr_crypto_block_encrypt`](../crypto.lm2#L414):**

```lm2
crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-529)

Источник: [apr_crypto.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L372) · [apr_crypto.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_57b358449166ca40"></a>
## `apr_crypto_block_encrypt_finish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@uchar` | Адрес buffer, в который будут записываться данные. Этот buffer должен уже существовать, и обычно это тот же buffer, который используется apr_evp_crypt(). См. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Зашифровать окончательный блок данных и записать его.

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_encrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_encrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_encrypt_init().

**Форма вызова [`apr_crypto_block_encrypt_finish`](../crypto.lm2#L443):**

```lm2
crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-554)

Источник: [apr_crypto.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L394) · [apr_crypto.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3786d98a675ecaa6"></a>
## `apr_crypto_block_encrypt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | Возвращен context блока, см. примечание. |
| `iv` | `const_uchar_ptr_ptr` | Необязательный вектор инициализации. Если указан buffer NULL, IV будет создан случайным образом в пространстве, выделенном из пула. Если указанный buffer не NULL, будет использоваться IV в buffer. |
| `key` | `@const_apr_crypto_key_t` | Ключевая structure для использования. |
| `blockSize` | `@apr_size_t` | Размер блока шифра. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )
```

Инициализируйте context для шифрования произвольных данных с использованием заданного ключа.

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

**Форма вызова [`apr_crypto_block_encrypt_init`](../crypto.lm2#L213):**

```lm2
crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-504)

Источник: [apr_crypto.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L352) · [apr_crypto.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d6bb21ee3e862880"></a>
## `apr_crypto_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@apr_crypto_t` | context, который нужно использовать. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )
```

Очистите context шифрования/дешифрования.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. После очистки context можно использовать повторно, если это необходимо.

**Форма вызова [`apr_crypto_cleanup`](../crypto.lm2#L467):**

```lm2
crypto\apr_util\crypto_cleanup(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-646)

Источник: [apr_crypto.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L483) · [apr_crypto.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L489)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_db9a131f5676ec67"></a>
## `apr_crypto_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - пул для регистрации очистки |
| `buffer` | `@` | - buffer для обнуления |
| `size` | `apr_size_t` | - размер buffer для обнуления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_clear ( apr_pool_t * pool , void * buffer , apr_size_t size )
```

Обнуление buffer, предоставляемого при очистке пула.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_crypto_clear`](../crypto.lm2#L190):**

```lm2
crypto\apr_util\crypto_clear(input_pool input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-131)

Источник: [apr_crypto.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L180) · [apr_crypto.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L187)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a58740df68124be2"></a>
## `apr_crypto_driver_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_crypto_driver_t` | - Используемый драйвер. |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )
```

Вернуть имя водителя.

**Результат:** Имя водителя.

**Форма вызова [`apr_crypto_driver_name`](../crypto.lm2#L502):**

```lm2
crypto\apr_util\crypto_driver_name(input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-353)

Источник: [apr_crypto.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L234) · [apr_crypto.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d550a1a2d4518eb2"></a>
## `apr_crypto_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf1` | `const_void_ptr` | - первый buffer для сравнения |
| `buf2` | `const_void_ptr` | - второй buffer для сравнения |
| `size` | `apr_size_t` | - размер buffer для сравнения |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )
```

Тайминг атакует безопасное сравнение buffer, где время выполнения зависит не от сравниваемых byte, а исключительно от количества byte.

**Результат:** 1, если buffer равны, 0 в противном случае.

**Форма вызова [`apr_crypto_equals`](../crypto.lm2#L162):**

```lm2
crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-219)

Источник: [apr_crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L199) · [apr_crypto.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bc1bd54834744ca8"></a>
## `apr_crypto_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@@const_apu_err_t` | - structure результата |
| `f` | `@const_apr_crypto_t` | - pointer context |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )
```

Получите результат последней операции над context. Если результат NULL, операция прошла успешно.

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_error`](../crypto.lm2#L383):**

```lm2
crypto\apr_util\crypto_error(input_result input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-366)

Источник: [apr_crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L243) · [apr_crypto.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1287284031c59b07"></a>
## `apr_crypto_get_block_key_modes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `modes` | `@@apr_hash_t` | - хеш-таблица ключевых режимов, привязанных к константам. |
| `f` | `@const_apr_crypto_t` | - context шифрования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )
```

Получите hash table ключевых режимов, связанную с именем режима и pointer на apr_crypto_block_key_mode_t, который, в свою очередь, начинается с integer.

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_get_block_key_modes`](../crypto.lm2#L334):**

```lm2
crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-421)

Источник: [apr_crypto.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L285) · [apr_crypto.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34fe1c2bd4bccf18"></a>
## `apr_crypto_get_block_key_types`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `types` | `@@apr_hash_t` | - хэш-таблица type ключей, привязанных к константам. |
| `f` | `@const_apr_crypto_t` | - context шифрования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )
```

Получите hash table type ключей, основанную на имени type и pointer на apr_crypto_block_key_type_t, который, в свою очередь, начинается с integer.

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_get_block_key_types`](../crypto.lm2#L348):**

```lm2
crypto\apr_util\crypto_get_block_key_types(input_types input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-406)

Источник: [apr_crypto.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L273) · [apr_crypto.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f6df5af38a9d3e8"></a>
## `apr_crypto_get_driver`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@@const_apr_crypto_driver_t` | - pointer на структуру драйвера. |
| `name` | `const_char_ptr` | - имя водителя |
| `params` | `const_char_ptr` | - array parameter инициализации |
| `result` | `@@const_apu_err_t` | - результат и сообщение об ошибке при сбое |
| `pool` | `@apr_pool_t` | - (процессный) пул для регистрации очистки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )
```

Получить структуру драйвера для имени

NSS: параметры могут иметь ключи "dir", "key3", "cert7"  и "secmod", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом или табуляцией. Если значение содержит пробел, заключите всю пару значений ключа в кавычки: "dir=My Directory".
OpenSSL: в настоящее время параметры не поддерживаются.

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова [`apr_crypto_get_driver`](../crypto.lm2#L369):**

```lm2
crypto\apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-241)

Источник: [apr_crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L211) · [apr_crypto.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9fc638f157ca79a3"></a>
## `apr_crypto_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - пул для регистрации любых очисток при завершении работы и т. д. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )
```

Выполните однократную инициализацию. Звоните только один раз.

**Результат:** APR_NOTIMPL в случае отсутствия поддержки шифрования.

**Форма вызова [`apr_crypto_init`](../crypto.lm2#L479):**

```lm2
crypto\apr_util\crypto_init(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-94)

Источник: [apr_crypto.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L172) · [apr_crypto.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L178)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6b57c375184449b"></a>
## `apr_crypto_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | Ключ вернулся, см. примечание. |
| `rec` | `@const_apr_crypto_key_rec_t` | Ключевая record, из которой будет получен ключ. |
| `f` | `@const_apr_crypto_t` | context, который нужно использовать. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )
```

Создайте ключ на основе предоставленного секретного кода или фразы-пароля. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.

**Форма вызова [`apr_crypto_key`](../crypto.lm2#L297):**

```lm2
crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-443)

Источник: [apr_crypto.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L297) · [apr_crypto.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b7d698f2f353e928"></a>
## `apr_crypto_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@@apr_crypto_t` | - здесь будет записан pointer context |
| `driver` | `@const_apr_crypto_driver_t` | - драйвер для использования |
| `params` | `const_char_ptr` | - array ключевых parameter |
| `pool` | `@apr_pool_t` | - пул процессов |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )
```

Создайте context для поддержки шифрования. Ключи, сертификаты, алгоритмы и другие parameter будут установлены для каждого context. Одновременно можно создать более одного context. Очистка будет автоматически зарегистрирована в данном пуле, чтобы гарантировать корректное завершение работы. NSS: на данный момент parameter не поддерживаются. OpenSSL: parameter могут иметь ключ "engine", за которым следуют знак равенства и значение.

**Результат:** APR_EINVAL, если f, driver или pool равен NULL. APR_ENOENGINE, если указанный криптографический механизм не существует. APR_EINITENGINE, если этот механизм невозможно инициализировать.

**Форма вызова [`apr_crypto_make`](../crypto.lm2#L319):**

```lm2
crypto\apr_util\crypto_make(input_f input_driver input_params input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-387)

Источник: [apr_crypto.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L253) · [apr_crypto.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_23fe10a3d3c364cd"></a>
## `apr_crypto_memzero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | - buffer для обнуления |
| `size` | `apr_size_t` | - размер buffer для обнуления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )
```

Обнулить переданный buffer так, чтобы compiler не мог удалить это обнуление при оптимизации.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_crypto_memzero`](../crypto.lm2#L175):**

```lm2
crypto\apr_util\crypto_memzero(input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-155)

Источник: [apr_crypto.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L190) · [apr_crypto.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L197)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_67da53c606587b9c"></a>
## `apr_crypto_passphrase`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | Ключ вернулся, см. примечание. |
| `ivSize` | `@apr_size_t` | Размер вектора инициализации будет возвращен в зависимости от того, подходит ли IV для этого type шифрования. |
| `pass` | `const_char_ptr` | Используемая парольная фраза. |
| `passLen` | `apr_size_t` | Длина парольной фразы в byte |
| `salt` | `const_uchar_ptr` | Соль, которую можно использовать. |
| `saltLen` | `apr_size_t` | Длина соли в byte |
| `type` | `const_apr_crypto_block_key_type_e` | 3DES_192, AES_128, AES_192, AES_256. |
| `mode` | `const_apr_crypto_block_key_mode_e` | Электронная кодовая книга/цепочка блоков шифров. |
| `doPad` | `const_int` | Подложите при необходимости. |
| `iterations` | `const_int` | Количество итераций для использования в алгоритме |
| `f` | `@const_apr_crypto_t` | context, который нужно использовать. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )
```

Создайте ключ на основе заданной фразы-пароля. По умолчанию для генерации ключа из парольной фразы используется алгоритм PBKDF2. Ожидается, что одна и та же фраза-пароль будет генерировать один и тот же ключ независимо от используемой серверной криптоплатформы. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.
устарел: заменен на apr_crypto_key().

**Форма вызова [`apr_crypto_passphrase`](../crypto.lm2#L275):**

```lm2
crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-477)

Источник: [apr_crypto.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L316) · [apr_crypto.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c43a0e80529fa71f"></a>
## `apr_crypto_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_crypto_driver_t` | - драйвер для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )
```

Завершите работу криптобиблиотеки.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. Ожидается, что после завершения работы function инициализации можно будет вызвать снова.

**Форма вызова [`apr_crypto_shutdown`](../crypto.lm2#L491):**

```lm2
crypto\apr_util\crypto_shutdown(input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_crypto.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-657)

Источник: [apr_crypto.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L491) · [apr_crypto.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L497)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c811f3898dfb9c57"></a>
## `apr_date_checkmask`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | string для сравнения |
| `mask` | `const_char_ptr` | Символы mask (произвольный максимум — символы 256):  '\@' – заглавная буква '\$' – строчная буква '\&' – шестнадцатеричная цифра '#' – цифра '~' – цифра или пробел '*' – проглотить оставшиеся символы |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )
```

Сравнение string с mask. mask проверяет точное совпадение любого другого символа.

**Результат:** 1, если string совпадает, 0 в противном случае.

**Форма вызова [`apr_date_checkmask`](../os.lm2#L13987):**

```lm2
os\time\apr_util\date_checkmask(input_data input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_date.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-55)

Источник: [apr_date.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L45) · [apr_date.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L60)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b368021b454eb48"></a>
## `apr_date_parse_http`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date` | `const_char_ptr` | Дата в одном из трех format, указанных выше. |

**Тип результата LMX:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )
```

Анализирует дату HTTP в одной из трех стандартных форм:

Вс, 06 ноя 1994 08:49:37 GMT  ; RFC 822, обновлено RFC 1123
воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
Sun ноя 6 08:49:37 1994       ; ANSI C's asctime() format

**Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

**Форма вызова [`apr_date_parse_http`](../os.lm2#L13999):**

```lm2
os\time\apr_util\date_parse_http(input_date)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_date.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-145)

Источник: [apr_date.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L62) · [apr_date.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L73)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bc8f1e28e0ba5d1"></a>
## `apr_date_parse_rfc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date` | `const_char_ptr` | Дата в одном из format выше |

**Тип результата LMX:** `apr_time_t`.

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

**Форма вызова [`apr_date_parse_rfc`](../os.lm2#L14008):**

```lm2
os\time\apr_util\date_parse_rfc(input_date)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_date.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-319)

Источник: [apr_date.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L75) · [apr_date.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L99)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ec09b7891bd18b77"></a>
## `apr_dbd_check_conn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - соединение для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )
```

check_conn: проверить состояние подключения к базе данных.

**Результат:** APR_SUCCESS или ошибка

**Форма вызова [`apr_dbd_check_conn`](../db.lm2#L21676):**

```lm2
db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-293)

Источник: [apr_dbd.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L186) · [apr_dbd.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a0419a6ef21d4ade"></a>
## `apr_dbd_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - структура драйвера. |
| `handle` | `@apr_dbd_t` | - ручка для закрытия |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_close: закрыть соединение с серверной частью.

**Результат:** APR_SUCCESS для статуса успеха или ошибки.

**Форма вызова [`apr_dbd_close`](../db.lm2#L21506):**

```lm2
db\sql\apr_util\dbd_close(input_driver input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-276)

Источник: [apr_dbd.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L159) · [apr_dbd.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cd8bef857be86de5"></a>
## `apr_dbd_datum_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `row` | `@apr_dbd_row_t` | - pointer строки |
| `col` | `int` | - номер записи |
| `type` | `apr_dbd_type_e` | - type данных, которые нужно получить |
| `data` | `@` | - pointer на данные, выделенные вызывающим объектом |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )
```

apr_dbd_datum_get: получить двоичную запись из строки

**Результат:** APR_SUCCESS в случае успеха, APR_ENOENT, если данные NULL или APR_EGENERAL.

**Форма вызова [`apr_dbd_datum_get`](../db.lm2#L21492):**

```lm2
db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-568)

Источник: [apr_dbd.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L530) · [apr_dbd.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3deef951a4aaabff"></a>
## `apr_dbd_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - связь |
| `errnum` | `int` | - error code из операции, которая вернула ошибку |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )
```

apr_dbd_error: получить текущее сообщение об ошибке (если есть)

**Результат:** текущее сообщение об ошибке базы данных или сообщение об errnum (зависит от реализации, игнорируется ли errnum)

**Форма вызова [`apr_dbd_error`](../db.lm2#L21536):**

```lm2
db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-354)

Источник: [apr_dbd.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L344) · [apr_dbd.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_accc3489094b6d87"></a>
## `apr_dbd_escape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения результата |
| `string` | `const_char_ptr` | - string для выхода |
| `handle` | `@apr_dbd_t` | - связь |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )
```

apr_dbd_escape: экранируйте string, чтобы ее можно было безопасно использовать в запросе/выборе.

**Результат:** сбежавшая, безопасная string

**Форма вызова [`apr_dbd_escape`](../db.lm2#L21602):**

```lm2
db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-360)

Источник: [apr_dbd.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L355) · [apr_dbd.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7b3340a9777762f7"></a>
## `apr_dbd_get_driver`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - (процессный) пул для регистрации очистки |
| `name` | `const_char_ptr` | - имя водителя |
| `driver` | `@@const_apr_dbd_driver_t` | - pointer на структуру драйвера. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )
```

apr_dbd_get_driver: получить структуру драйвера для имени.

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова [`apr_dbd_get_driver`](../db.lm2#L21418):**

```lm2
db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-155)

Источник: [apr_dbd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L95) · [apr_dbd.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a02ce0175e4c020"></a>
## `apr_dbd_get_entry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `row` | `@apr_dbd_row_t` | - pointer строки |
| `col` | `int` | - номер записи |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )
```

apr_dbd_get_entry: получить запись из строки

**Результат:** значение из строки или NULL, если столбец выходит за пределы.

**Форма вызова [`apr_dbd_get_entry`](../db.lm2#L21472):**

```lm2
db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-342)

Источник: [apr_dbd.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L323) · [apr_dbd.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_68a6a19f0d5a349b"></a>
## `apr_dbd_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - pointer набора результатов |
| `col` | `int` | - номер записи |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )
```

apr_dbd_get_name: получить имя записи из набора результатов.

**Результат:** имя записи или NULL, если столбец выходит за пределы.

**Форма вызова [`apr_dbd_get_name`](../db.lm2#L21456):**

```lm2
db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-348)

Источник: [apr_dbd.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L333) · [apr_dbd.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f118a40cefee3cf"></a>
## `apr_dbd_get_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для выделения строки |
| `res` | `@apr_dbd_results_t` | - pointer набора результатов |
| `row` | `@@apr_dbd_row_t` | - pointer на pointer строки.  При входе может указывать на NULL. |
| `rownum` | `int` | - номер строки (считая от 1), либо -1 для "next row". Игнорируется, если произвольный доступ не поддерживается. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )
```

apr_dbd_get_row: получить строку из набора результатов.

**Результат:** 0 — успех, -1 — число строк выходит за пределы допустимого диапазона или данные завершены.

**Форма вызова [`apr_dbd_get_row`](../db.lm2#L21660):**

```lm2
db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-334)

Источник: [apr_dbd.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L309) · [apr_dbd.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b5a20d7783e3a70d"></a>
## `apr_dbd_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - пул для регистрации любых очисток при завершении работы и т. д. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )
```

apr_dbd_init: выполнить однократную инициализацию. Звоните только один раз.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbd_init`](../db.lm2#L21881):**

```lm2
db\sql\apr_util\dbd_init(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-90)

Источник: [apr_dbd.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L89) · [apr_dbd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ecdcc3ba5f672b2d"></a>
## `apr_dbd_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )
```

apr_dbd_name: узнать имя драйвера

**Результат:** - имя

**Форма вызова [`apr_dbd_name`](../db.lm2#L21893):**

```lm2
db\sql\apr_util\dbd_name(input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-282)

Источник: [apr_dbd.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L170) · [apr_dbd.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3913aa85c9090c39"></a>
## `apr_dbd_native_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - Ручка apr_dbd |

**Тип результата LMX:** `@`.

```c
APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_native_handle: получить собственный handle базовой базы данных.

**Результат:** - родная ручка

**Форма вызова [`apr_dbd_native_handle`](../db.lm2#L21519):**

```lm2
db\sql\apr_util\dbd_native_handle(input_driver input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-287)

Источник: [apr_dbd.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L177) · [apr_dbd.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_82aed1ebad0c77a3"></a>
## `apr_dbd_num_cols`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - набор результатов. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_cols: получить количество столбцов в наборе результатов.

**Результат:** количество столбцов

**Форма вызова [`apr_dbd_num_cols`](../db.lm2#L21432):**

```lm2
db\sql\apr_util\dbd_num_cols(input_driver input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-322)

Источник: [apr_dbd.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L290) · [apr_dbd.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d5a16780e10b13f9"></a>
## `apr_dbd_num_tuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - набор результатов. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_tuples: получить количество строк в наборе результатов синхронного выбора.

**Результат:** количество строк или -1, если результаты асинхронные

**Форма вызова [`apr_dbd_num_tuples`](../db.lm2#L21440):**

```lm2
db\sql\apr_util\dbd_num_tuples(input_driver input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-328)

Источник: [apr_dbd.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L299) · [apr_dbd.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dc9920e6c348060"></a>
## `apr_dbd_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - структура драйвера. |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `params` | `const_char_ptr` | - argument драйвера (зависят от реализации) |
| `handle` | `@@apr_dbd_t` | - pointer на handle возврата |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )
```

apr_dbd_open: открыть соединение с серверной частью.

**Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

см.: apr_dbd_open_ex

**Форма вызова [`apr_dbd_open`](../db.lm2#L21640):**

```lm2
db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-235)

Источник: [apr_dbd.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L145) · [apr_dbd.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_75d9368837832de1"></a>
## `apr_dbd_open_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - структура драйвера. |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `params` | `const_char_ptr` | - argument драйвера (зависят от реализации) |
| `handle` | `@@apr_dbd_t` | - pointer на handle возврата |
| `error` | `const_char_ptr_ptr` | - описательная ошибка. |

**Тип результата LMX:** `apr_status_t`.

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

**Форма вызова [`apr_dbd_open_ex`](../db.lm2#L21622):**

```lm2
db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-213)

Источник: [apr_dbd.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L108) · [apr_dbd.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4da9dde6840d4781"></a>
## `apr_dbd_pbquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `args` | `const_void_ptr_ptr` | - двоичные аргументы для подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )
```

apr_dbd_pbquery: запрос с использованием подготовленного оператора + двоичные аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pbquery`](../db.lm2#L21763):**

```lm2
db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-523)

Источник: [apr_dbd.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L466) · [apr_dbd.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6758ed56751e4344"></a>
## `apr_dbd_pbselect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `args` | `const_void_ptr_ptr` | - двоичные аргументы для подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )
```

apr_dbd_pbselect: выберите, используя подготовленный оператор + двоичные аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pbselect`](../db.lm2#L21805):**

```lm2
db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-532)

Источник: [apr_dbd.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L481) · [apr_dbd.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4306b2ba5257e0f7"></a>
## `apr_dbd_pquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const_char_ptr_ptr` | - аргументы подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )
```

apr_dbd_pquery: запрос с использованием подготовленного оператора + аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pquery`](../db.lm2#L21741):**

```lm2
db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-478)

Источник: [apr_dbd.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L401) · [apr_dbd.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ca87bd9112208903"></a>
## `apr_dbd_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения результата |
| `handle` | `@apr_dbd_t` | - связь |
| `query` | `const_char_ptr` | - запрос SQL |
| `label` | `const_char_ptr` | - Ярлык для подготовленного заявления. используйте NULL для временных подготовленных операторов (например, в запросе в httpd) |
| `statement` | `@@apr_dbd_prepared_t` | - заявление подготовить.  Может указывать на ноль при входе. |

**Тип результата LMX:** `int`.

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

**Форма вызова [`apr_dbd_prepare`](../db.lm2#L21717):**

```lm2
db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-367)

Источник: [apr_dbd.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L367) · [apr_dbd.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_301b14438ea34b9d"></a>
## `apr_dbd_pselect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const_char_ptr_ptr` | - аргументы подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )
```

apr_dbd_pselect: выберите с помощью подготовленного оператора + аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pselect`](../db.lm2#L21854):**

```lm2
db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-487)

Источник: [apr_dbd.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L417) · [apr_dbd.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6de3d6ed4849493a"></a>
## `apr_dbd_pvbquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvbquery: запрос с использованием подготовленного оператора + двоичные аргументы

... - список varargs двоичных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvbquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_dbd.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-541)

Источник: [apr_dbd.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L498) · [apr_dbd.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c66a9a5a109a231a"></a>
## `apr_dbd_pvbselect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvbselect: выберите, используя подготовленный оператор + двоичные аргументы

... - список varargs двоичных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvbselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_dbd.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-554)

Источник: [apr_dbd.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L513) · [apr_dbd.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6be10522cff7f7dd"></a>
## `apr_dbd_pvquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvquery: запрос с использованием подготовленного оператора + аргументы

... - список переменных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_dbd.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-496)

Источник: [apr_dbd.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L434) · [apr_dbd.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dad671ab628af7bd"></a>
## `apr_dbd_pvselect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvselect: выберите с помощью подготовленного оператора + аргументы

... - список переменных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_dbd.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-509)

Источник: [apr_dbd.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L449) · [apr_dbd.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2dfcaea9b96b059f"></a>
## `apr_dbd_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `const_char_ptr` | - оператор SQL для выполнения |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )
```

apr_dbd_query: выполнить запрос SQL, который не возвращает набор результатов.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_query`](../db.lm2#L21554):**

```lm2
db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-307)

Источник: [apr_dbd.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L263) · [apr_dbd.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_62a68b8865d915f3"></a>
## `apr_dbd_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения набора результатов |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на pointer набора результатов.  При входе может указывать на NULL. |
| `statement` | `const_char_ptr` | - оператор SQL для выполнения |
| `random` | `int` | - 1 для поддержки произвольного доступа к результатам (поиск любой строки); 0 для поддержки только циклического перебора результатов по порядку (асинхронный доступ — быстрее) |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )
```

apr_dbd_select: выполнить запрос SQL, который возвращает набор результатов.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_select`](../db.lm2#L21828):**

```lm2
db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-314)

Источник: [apr_dbd.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L274) · [apr_dbd.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_614a4ae39d730047"></a>
## `apr_dbd_set_dbname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `name` | `const_char_ptr` | - база данных для выбора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )
```

apr_dbd_set_dbname: выберите имя базы данных. Может быть неактивен, если не поддерживается.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_set_dbname`](../db.lm2#L21694):**

```lm2
db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-300)

Источник: [apr_dbd.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L196) · [apr_dbd.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L204)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7db1e1860bf07ebe"></a>
## `apr_dbd_transaction_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | Пул APR, связанный с транзакцией базы данных и её очисткой. † |
| `trans` | `@apr_dbd_transaction_t` | - сделка. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_end: завершить транзакцию (фиксация в случае успеха, откат в случае ошибки). Может быть, нет операции.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_transaction_end`](../db.lm2#L21870):**

```lm2
db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-255)

Источник: [apr_dbd.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L226) · [apr_dbd.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L235)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0de1514c4ba9fff3"></a>
## `apr_dbd_transaction_mode_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `trans` | `@apr_dbd_transaction_t` | - сделка |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_mode_get: получить режим транзакции

**Результат:** способ транзакции

**Форма вызова [`apr_dbd_transaction_mode_get`](../db.lm2#L21568):**

```lm2
db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-263)

Источник: [apr_dbd.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L243) · [apr_dbd.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f9f461b6f2e2de6"></a>
## `apr_dbd_transaction_mode_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `trans` | `@apr_dbd_transaction_t` | - сделка |
| `mode` | `int` | - новый режим транзакции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )
```

apr_dbd_transaction_mode_set: установить режим транзакции

**Результат:** режим транзакции, действующий после звонка

**Форма вызова [`apr_dbd_transaction_mode_set`](../db.lm2#L21584):**

```lm2
db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-269)

Источник: [apr_dbd.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L252) · [apr_dbd.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L259)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_737c2c23dc136946"></a>
## `apr_dbd_transaction_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для использования сообщений об ошибках (если таковые имеются). |
| `handle` | `@apr_dbd_t` | - соединение с БД |
| `trans` | `@@apr_dbd_transaction_t` | - ptr к транзакции.  Может быть нулевым при входе |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )
```

apr_dbd_transaction_start: начать транзакцию. Может быть, нет операции.

Обратите внимание, что режимы транзакций, устанавливаемые вызовом apr_dbd_transaction_mode_set(), будут влиять на все вызовы запроса/выбора в транзакции. По умолчанию любая ошибка в запросе/выборе во время транзакции приведет к тому, что транзакция унаследует error code, и любые дальнейшие вызовы запроса/выбора немедленно завершатся ошибкой. Переведите транзакцию в режим «игнорировать ошибки " mode to avoid that. Use "rollback», чтобы выполнить явный откат.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_transaction_start`](../db.lm2#L21781):**

```lm2
db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbd.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-242)

Источник: [apr_dbd.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L207) · [apr_dbd.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7026fee57f8e0ae9"></a>
## `apr_dbm_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных, которую нужно закрыть |

```c
APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )
```

Закройте файл dbm, ранее открытый apr_dbm_open.

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_close`](../db.lm2#L845):**

```lm2
db\apr_util\dbm_close(input_dbm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-215)

Источник: [apr_dbm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L115) · [apr_dbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_24b7bb54c796a78b"></a>
## `apr_dbm_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Ключевые данные record, которую нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )
```

Удаление значения record dbm по ключу Удаление несуществующей record не является ошибкой.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_delete`](../db.lm2#L260):**

```lm2
db\apr_util\dbm_delete(input_dbm input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-232)

Источник: [apr_dbm.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L138) · [apr_dbm.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L144)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_edb335f19c671368"></a>
## `apr_dbm_exists`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Данные, описывающие ключ к тестированию |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )
```

Поиск ключа в базе данных

**Нативный результат:** `int`.

**Форма вызова [`apr_dbm_exists`](../db.lm2#L272):**

```lm2
db\apr_util\dbm_exists(input_dbm input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-237)

Источник: [apr_dbm.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L146) · [apr_dbm.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7f2bb196cb2228e3"></a>
## `apr_dbm_fetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Ключевые данные для поиска этой record |
| `pvalue` | `@apr_datum_t` | Данные значения, полученные для этой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_fetch ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t * pvalue )
```

Получить значение record dbm по ключу

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_fetch`](../db.lm2#L302):**

```lm2
db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-220)

Источник: [apr_dbm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L121) · [apr_dbm.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_512008832dec1efe"></a>
## `apr_dbm_firstkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `pkey` | `@apr_datum_t` | Ключевые данные первой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Получить первый ключ record из базы данных

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_firstkey`](../db.lm2#L315):**

```lm2
db\apr_util\dbm_firstkey(input_dbm input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-242)

Источник: [apr_dbm.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L153) · [apr_dbm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L158)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_606fbf4113556aaa"></a>
## `apr_dbm_freedatum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `data` | `apr_datum_t` | Данные для освобождения. |

```c
APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )
```

Заранее выбросьте всю memory, связанную с apr_datum_t.

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_freedatum`](../db.lm2#L248):**

```lm2
db\apr_util\dbm_freedatum(input_dbm input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-252)

Источник: [apr_dbm.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L167) · [apr_dbm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d05e60315cfecc43"></a>
## `apr_dbm_get_usednames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для распределения used1 и used2. |
| `pathname` | `const_char_ptr` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const_char_ptr_ptr` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const_char_ptr_ptr` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

```c
APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )
```

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_get_usednames`](../db.lm2#L665):**

```lm2
db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-288)

Источник: [apr_dbm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L205) · [apr_dbm.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_97f5c7a50d6273a9"></a>
## `apr_dbm_get_usednames_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для распределения used1 и used2. |
| `type` | `const_char_ptr` | type DBM, о котором вам нужна информация @see apr_dbm_open_ex. |
| `pathname` | `const_char_ptr` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const_char_ptr_ptr` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const_char_ptr_ptr` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )
```

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

**Результат:** Ошибка, если указанный type недействителен.

**Форма вызова [`apr_dbm_get_usednames_ex`](../db.lm2#L646):**

```lm2
db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-272)

Источник: [apr_dbm.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L185) · [apr_dbm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L199)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0f108be064c1a753"></a>
## `apr_dbm_geterror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `errcode` | `@int` | Значение ошибки, специфичное для DBM (для ведения журнала). Если это не требуется, это может быть NULL. |
| `errbuf` | `@char` | Место для хранения текста ошибки |
| `errbufsize` | `apr_size_t` | Размер предоставленного buffer |

**Тип результата LMX:** `@char`.

```c
APU_DECLARE ( char * ) apr_dbm_geterror ( apr_dbm_t * dbm , int * errcode , char * errbuf , apr_size_t errbufsize )
```

Сообщайте дополнительную информацию в случае сбоя function apr_dbm.

**Результат:** parameter errbuf для удобства.

**Форма вызова [`apr_dbm_geterror`](../db.lm2#L340):**

```lm2
db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-257)

Источник: [apr_dbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L174) · [apr_dbm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0e2e91b990ac8996"></a>
## `apr_dbm_nextkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `pkey` | `@apr_datum_t` | Ключевые данные следующей record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Получить следующий ключ record из базы данных

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_nextkey`](../db.lm2#L322):**

```lm2
db\apr_util\dbm_nextkey(input_dbm input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-247)

Источник: [apr_dbm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L160) · [apr_dbm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fdf570a0e1102c99"></a>
## `apr_dbm_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | Недавно открытая база данных |
| `name` | `const_char_ptr` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `@apr_pool_t` | Пул, который будет использоваться при создании базы данных |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Откройте файл dbm по имени файла. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_open`](../db.lm2#L785):**

```lm2
db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-208)

Источник: [apr_dbm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L95) · [apr_dbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_44e6098ad66969fb"></a>
## `apr_dbm_open_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | Недавно открытая база данных |
| `type` | `const_char_ptr` | type DBM (не все могут быть доступны во время выполнения)  db для файлов Berkeley DB gdbm для файлов GDBM ndbm для файлов NDBM sdbm для файлов SDBM (всегда доступен) default для type DBM по умолчанию |
| `name` | `const_char_ptr` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `@apr_pool_t` | Пул, который будет использоваться при создании базы данных |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Откройте файл dbm по имени файла и type DBM. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов. В apr-util 0.9 и 1.x type arg был нечувствителен к регистру. Это было крайне неэффективно, и начиная с 2.x имя базы данных должно быть указано в правильном регистре (нижний регистр для всех связанных поставщиков).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_open_ex`](../db.lm2#L812):**

```lm2
db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-193)

Источник: [apr_dbm.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L61) · [apr_dbm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_759a2985990f25c3"></a>
## `apr_dbm_store`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Ключевые данные для хранения этой record |
| `value` | `apr_datum_t` | Значение, которое нужно сохранить в этой record. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_store ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t value )
```

Сохранение значения record dbm по ключу

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_store`](../db.lm2#L287):**

```lm2
db\apr_util\dbm_store(input_dbm input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_dbm.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-226)

Источник: [apr_dbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L129) · [apr_dbm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f8d951be2bf15aaa"></a>
## `apr_dynamic_fn_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const_char_ptr` | Имя дополнительной функции в реестре для регистрации или получения. † |
| `pfn` | `@apr_opt_fn_t` | Реализация функции для публикации под именем в реестре дополнительных функций. † |

```c
APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_dynamic_fn_register`](../os.lm2#L1913):**

```lm2
os\apr_util\dynamic_fn_register(input_szName input_pfn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-384)

Источник: [apr_optional.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L60) · [apr_optional.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_574657af30eabda2"></a>
## `apr_dynamic_fn_retrieve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const_char_ptr` | Имя дополнительной функции в реестре для регистрации или получения. † |

**Тип результата LMX:** `@apr_opt_fn_t`.

```c
APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )
```

Частная function! не используйте!

**Нативный результат:** `apr_opt_fn_t *`.

**Форма вызова [`apr_dynamic_fn_retrieve`](../os.lm2#L1846):**

```lm2
os\apr_util\dynamic_fn_retrieve(input_szName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-373)

Источник: [apr_optional.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L75) · [apr_optional.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2798b17fcef3bf4"></a>
## `apr_hook_debug_show`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const_char_ptr` | Название крючка |
| `aszPre` | `const_char_ptr_const_ptr` | Все function в array-предшественнике |
| `aszSucc` | `const_char_ptr_const_ptr` | Все function в array-преемнике |

```c
APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )
```

Выведите всю информацию о текущем хуке. Это используется в целях отладки.

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_debug_show`](../os.lm2#L1902):**

```lm2
os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-286)

Источник: [apr_hooks.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L337) · [apr_hooks.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bad3f18a02484903"></a>
## `apr_hook_deregister_all`

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_deregister_all ( void )
```

Удалить все зарегистрированные на данный момент function.

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_deregister_all`](../os.lm2#L1969):**

```lm2
os\apr_util\hook_deregister_all()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [apr_hooks.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-266)

Источник: [apr_hooks.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L348) · [apr_hooks.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f57e94f41348b69"></a>
## `apr_hook_sort_all`

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_sort_all ( void )
```

Сортировка всех зарегистрированных function для данного хука.

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_sort_all`](../os.lm2#L1975):**

```lm2
os\apr_util\hook_sort_all()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [apr_hooks.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-244)

Источник: [apr_hooks.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L332) · [apr_hooks.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_140d5b89a8157590"></a>
## `apr_hook_sort_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szHookName` | `const_char_ptr` | Имя хука, для которого зарегистрирована function. |
| `aHooks` | `@@apr_array_header_t` | array, в котором хранятся все function для этого хука. |

```c
APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )
```

Зарегистрируйте function-перехватчик для сортировки.

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_sort_register`](../os.lm2#L1925):**

```lm2
os\apr_util\hook_sort_register(input_szHookName input_aHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-229)

Источник: [apr_hooks.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L325) · [apr_hooks.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4aaa1548f62a4f22"></a>
## `apr_ldap_get_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `ldap` | `@LDAP` | Ручка LDAP |
| `option` | `int` | Опция LDAP_OPT_* для возврата |
| `outvalue` | `@` | Возвращаемое значение (если есть) |
| `result_err` | `@@apr_ldap_err_t` | structure apr_ldap_err_t содержала подробные результаты операции. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_get_option ( apr_pool_t * pool , LDAP * ldap , int option , void * outvalue , apr_ldap_err_t * * result_err )
```

APR LDAP получить function опции

Эта function получает значения опций из данного сеанса LDAP, если он был указан. Он соответствует встроенной function ldap_get_option().

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_get_option`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_option.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-51) · [apr_ldap_stub.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-100)

Источник: [apr_ldap_option.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L205) · [apr_ldap_option.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4b413b6d75915493"></a>
## `apr_ldap_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `result_err` | `@@apr_ldap_err_t` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_info ( apr_pool_t * pool , apr_ldap_err_t * * result_err )
```

APR LDAP информационная function

Эта function возвращает string, описывающую используемый в настоящее время набор инструментов LDAP. string помещается внутри result_err->reason.

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_info`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_init.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-203) · [apr_ldap_stub.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-66)

Источник: [apr_ldap_init.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L146) · [apr_ldap_init.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_48c47bb17372a2ab"></a>
## `apr_ldap_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `ldap` | `@@LDAP` | Ручка LDAP |
| `hostname` | `const_char_ptr` | Имя хоста, к которому необходимо подключиться. Это может быть либо имя DNS, либо адрес IP. |
| `portno` | `int` | Порт для подключения |
| `secure` | `int` | Режим безопасности, который нужно установить |
| `result_err` | `@@apr_ldap_err_t` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_init ( apr_pool_t * pool , LDAP * * ldap , const char * hostname , int portno , int secure , apr_ldap_err_t * * result_err )
```

APR LDAP инициализация function

Эта function отвечает за инициализацию соединения LDAP независимым от инструментария способом. Он выполняет работу ldap_init() из API C.

Он обрабатывает как случай SSL, так и случай, отличный от SSL, и пытается скрыть настройку сложности от пользователя. Эта function предполагает, что все необходимые настройки сертификата уже выполнены.

Если необходимо включить SSL или STARTTLS и базовый набор инструментов поддерживает его, для
безопасный:

APR_LDAP_NONE: Без шифрования. APR_LDAP_SSL: SSL encryption (ldaps://) APR_LDAP_STARTTLS: Принудительно использовать STARTTLS на ldap://. Инструментарий Novell может установить режим SSL только с помощью этой function. Чтобы обойти это ограничение, установите здесь режим SSL, если сертификаты клиента для каждого соединения отсутствуют, в противном случае установите здесь безопасный APR_LDAP_NONE, затем установите сертификаты клиента для каждого соединения, а затем установите режим SSL с помощью apr_ldap_set_option(). Поскольку Novell не поддерживает клиентские сертификаты для каждого соединения, эта проблема решена, сохраняя при этом совместимость с другими наборами инструментов LDAP.

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_init.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-147) · [apr_ldap_stub.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-73)

Источник: [apr_ldap_init.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L105) · [apr_ldap_init.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_efbec99ade192405"></a>
## `apr_ldap_is_ldap_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const_char_ptr` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )
```

Это URL URL-адрес ldap? ldap://

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldap_url`](../os.lm2#L1856):**

```lm2
os\apr_util\ldap_is_ldap_url(input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_ldap_url.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-117)

Источник: [apr_ldap_url.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L70) · [apr_ldap_url.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3ed1f46050fa5750"></a>
## `apr_ldap_is_ldapi_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const_char_ptr` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )
```

Это URL URL-адрес socket ldap? лдапи://

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldapi_url`](../os.lm2#L1862):**

```lm2
os\apr_util\ldap_is_ldapi_url(input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_ldap_url.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-157)

Источник: [apr_ldap_url.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L82) · [apr_ldap_url.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02b19af014b32af1"></a>
## `apr_ldap_is_ldaps_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const_char_ptr` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )
```

Это URL URL-адрес SSL ldap? ldaps://

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldaps_url`](../os.lm2#L1868):**

```lm2
os\apr_util\ldap_is_ldaps_url(input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_ldap_url.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-137)

Источник: [apr_ldap_url.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L76) · [apr_ldap_url.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2024a8a47aa497c8"></a>
## `apr_ldap_rebind_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `ld` | `@LDAP` | Соединительная ручка LDAP |
| `bindDN` | `const_char_ptr` | Привязка DN будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |
| `bindPW` | `const_char_ptr` | Пароль привязки, который будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )
```

APR LDAP rebind_add function

Эта function создает запись перекрестной ссылки для указанного соединения ldap. callback повторной привязки будет искать это соединение ldap, чтобы получить bindDN и bindPW для использования в любых привязках во время отслеживания рефералов.

Эта function добавит callback к переданному handle LDAP.

В пуле регистрируется очистка, позволяющая удалить эту запись при удалении пула. В качестве альтернативы можно вызвать apr_ldap_rebind_remove() для явного удаления записи по желанию.

**Нативный результат:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова `apr_ldap_rebind_add`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_rebind.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-98) · [apr_ldap_stub.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-126)

Источник: [apr_ldap_rebind.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L54) · [apr_ldap_rebind.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d00e96a31030c5e"></a>
## `apr_ldap_rebind_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для использования при создании xref_lock. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_init ( apr_pool_t * pool )
```

APR LDAP Инициализировать повторную lock

Эта function создает lock для управления доступом к списку внешних ссылок.

**Нативный результат:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова `apr_ldap_rebind_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_rebind.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-76) · [apr_ldap_stub.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-120)

Источник: [apr_ldap_rebind.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L45) · [apr_ldap_rebind.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e1f4fa297c19e7b4"></a>
## `apr_ldap_rebind_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ld` | `@LDAP` | Соединительная ручка LDAP |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )
```

APR LDAP rebind_remove function

Эта function удаляет запись перекрестной ссылки повторной привязки для указанного соединения ldap.

Если эта function не удалена явно, она будет вызываться автоматически при очистке пула.

**Нативный результат:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова `apr_ldap_rebind_remove`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_rebind.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-156) · [apr_ldap_stub.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-135)

Источник: [apr_ldap_rebind.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L80) · [apr_ldap_rebind.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d6016c025484b8a"></a>
## `apr_ldap_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `ldap` | `@LDAP` | Ручка LDAP |
| `option` | `int` | Опция LDAP_OPT_* для установки |
| `invalue` | `const_void_ptr` | Значение для установки |
| `result_err` | `@@apr_ldap_err_t` | structure apr_ldap_err_t содержала подробные результаты операции. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_set_option ( apr_pool_t * pool , LDAP * ldap , int option , const void * invalue , apr_ldap_err_t * * result_err )
```

APR LDAP установить function опции

Эта function устанавливает значения параметров для данного сеанса LDAP, если таковой был указан. Он соответствует встроенной function ldap_set_option().

Если опция не поддерживается набором инструментов LDAP, эта function попытается применить устаревшие function для достижения того же эффекта, в зависимости от платформы.

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_set_option`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_option.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-89) · [apr_ldap_stub.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-110)

Источник: [apr_ldap_option.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L223) · [apr_ldap_option.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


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

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_ssl_deinit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_init.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-116) · [apr_ldap_stub.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-93)

Источник: [apr_ldap_init.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L94) · [apr_ldap_init.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7a3cacdf1c29c9b0"></a>
## `apr_ldap_ssl_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `cert_auth_file` | `const_char_ptr` | Имя используемого сертификата может быть NULL. |
| `cert_file_type` | `int` | Указан type сертификата. Подробности см. в опции apr_ldap_set_option() APR_LDAP_OPT_TLS_CERT . |
| `result_err` | `@@apr_ldap_err_t` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_ssl_init ( apr_pool_t * pool , const char * cert_auth_file , int cert_file_type , apr_ldap_err_t * * result_err )
```

APR LDAP SSL Инициализация function

Эта function инициализирует SSL в базовом наборе инструментов LDAP, если это необходимо.

Если предоставлен сертификат CA, он установлен, однако установка сертификатов с помощью этого method устарела и будет удалена в APR v2.0.

Вместо этого для установки сертификатов следует использовать function apr_ldap_set_option() с опцией APR_LDAP_OPT_TLS_CERT.

Если поддержка SSL недоступна на этой платформе или при попытке установки сертификата возникла проблема, function вернет APR_EGENERAL. Дополнительную информацию об ошибках LDAP можно найти в result_err.

**Нативный результат:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова `apr_ldap_ssl_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C — варианты исходников:** [apr_ldap_init.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-59) · [apr_ldap_stub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-84)

Источник: [apr_ldap_init.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L66) · [apr_ldap_init.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9a39d891d8398ac"></a>
## `apr_ldap_url_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `url_in` | `const_char_ptr` | URL для анализа. |
| `ludpp` | `@@apr_ldap_url_desc_t` | structure для возврата взорванного URL |
| `result_err` | `@@apr_ldap_err_t` | structure результата операции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Разобрать LDAP URL.

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_url_parse`](../os.lm2#L1942):**

```lm2
os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_ldap_url.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-582)

Источник: [apr_ldap_url.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L100) · [apr_ldap_url.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bec7663d376d29b6"></a>
## `apr_ldap_url_parse_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `url_in` | `const_char_ptr` | URL для анализа. |
| `ludpp` | `@@apr_ldap_url_desc_t` | structure для возврата взорванного URL |
| `result_err` | `@@apr_ldap_err_t` | structure результата операции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Разобрать LDAP URL.

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_url_parse_ext`](../os.lm2#L1951):**

```lm2
os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_ldap_url.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-259)

Источник: [apr_ldap_url.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L88) · [apr_ldap_url.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e62a922beaef536"></a>
## `apr_md4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD4_DIGESTSIZE` | Дайджест MD4 |
| `input` | `const_uchar_ptr` | блок сообщений для использования |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )
```

Вычисление дайджеста MD4

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4`](../hash.lm2#L305):**

```lm2
hash\apr_util\md4(input_digest input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-280)

Источник: [apr_md4.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L120) · [apr_md4.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14fdb0e8c57c6028"></a>
## `apr_md4_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD4_DIGESTSIZE` | Финальный дайджест MD4 |
| `context` | `@apr_md4_ctx_t` | Контент MD4 мы дорабатываем. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )
```

Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_final`](../hash.lm2#L318):**

```lm2
hash\apr_util\md4_final(input_digest input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md4.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-246)

Источник: [apr_md4.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L110) · [apr_md4.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c98dc22cfc652bad"></a>
## `apr_md4_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | context MD4 для инициализации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )
```

MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_init`](../hash.lm2#L423):**

```lm2
hash\apr_util\md4_init(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md4.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-114)

Источник: [apr_md4.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L80) · [apr_md4.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3b3cf4cec83b1962"></a>
## `apr_md4_set_xlate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | Содержимое MD4, для которого необходимо настроить перевод. |
| `xlate` | `@apr_xlate_t` | handle перевода, используемый для этого context MD4. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )
```

Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_set_xlate`](../hash.lm2#L232):**

```lm2
hash\apr_util\md4_set_xlate(input_context input_xlate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md4.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-136)

Источник: [apr_md4.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L87) · [apr_md4.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_55407dfe1f9da87b"></a>
## `apr_md4_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | Содержимое MD4 для обновления. |
| `input` | `const_uchar_ptr` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )
```

MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_update`](../hash.lm2#L218):**

```lm2
hash\apr_util\md4_update(input_context input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md4.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-160)

Источник: [apr_md4.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L99) · [apr_md4.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1ab1e4ac11333a53"></a>
## `apr_md5`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD5_DIGESTSIZE` | Финальный дайджест MD5 |
| `input` | `const_void_ptr` | Блок сообщений, который нужно использовать |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )
```

MD5 за один шаг

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5`](../hash.lm2#L333):**

```lm2
hash\apr_util\md5(input_digest input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-321)

Источник: [apr_md5.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L122) · [apr_md5.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1675876de42f295f"></a>
## `apr_md5_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `password` | `const_char_ptr` | Пароль для кодирования |
| `salt` | `const_char_ptr` | Соляная string, используемая для кодирования. |
| `result` | `@char` | string для хранения закодированного пароля. |
| `nbytes` | `apr_size_t` | Размер buffer результатов |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )
```

Зашифруйте пароль, используя алгоритм MD5.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_encode`](../hash.lm2#L118):**

```lm2
hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-504)

Источник: [apr_md5.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L132) · [apr_md5.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a44d7ef737ab2cb6"></a>
## `apr_md5_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD5_DIGESTSIZE` | Финальный дайджест MD5 |
| `context` | `@apr_md5_ctx_t` | Контент MD5 мы дорабатываем. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )
```

Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_final`](../hash.lm2#L346):**

```lm2
hash\apr_util\md5_final(input_digest input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-288)

Источник: [apr_md5.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L113) · [apr_md5.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cb9b413e34888401"></a>
## `apr_md5_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | context MD5 для инициализации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )
```

MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_init`](../hash.lm2#L434):**

```lm2
hash\apr_util\md5_init(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-145)

Источник: [apr_md5.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L87) · [apr_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_234d00a809100534"></a>
## `apr_md5_set_xlate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | Содержимое MD5, для которого необходимо настроить перевод. |
| `xlate` | `@apr_xlate_t` | handle перевода, используемый для этого context MD5. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )
```

Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_set_xlate`](../hash.lm2#L262):**

```lm2
hash\apr_util\md5_set_xlate(input_context input_xlate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-163)

Источник: [apr_md5.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L93) · [apr_md5.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f3ad172afc5d1165"></a>
## `apr_md5_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | Содержимое MD5 для обновления. |
| `input` | `const_void_ptr` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )
```

MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_update`](../hash.lm2#L248):**

```lm2
hash\apr_util\md5_update(input_context input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_md5.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-278)

Источник: [apr_md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L102) · [apr_md5.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95b2ceac299340d7"></a>
## `apr_memcache_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const_apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Добавляет значение по ключу на сервере

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ уже существует на сервере.

**Форма вызова [`apr_memcache_add`](../db.lm2#L487):**

```lm2
db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-706)

Источник: [apr_memcache.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L298) · [apr_memcache.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L309)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc65b67bace5e8c0"></a>
## `apr_memcache_add_multget_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data_pool` | `@apr_pool_t` | пул, из которого создаются хэши и их элементы |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `values` | `@@apr_hash_t` | хеш ключей и значений, к которым будет добавлен этот ключ |

```c
APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )
```

Добавьте ключ в хэш для запроса multiget, если хэш (*значение) равен NULL, он будет создан.

**Нативный результат:** `void`.

**Форма вызова [`apr_memcache_add_multget_key`](../db.lm2#L679):**

```lm2
db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1147)

Источник: [apr_memcache.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L255) · [apr_memcache.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L263)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_92aa75cf9e6612c8"></a>
## `apr_memcache_add_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `server` | `@apr_memcache_server_t` | Сервер для добавления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )
```

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

**Нативный результат:** `apr_status_t`.

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

**Форма вызова [`apr_memcache_add_server`](../db.lm2#L542):**

```lm2
db\apr_util\memcache_add_server(input_mc input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-132)

Источник: [apr_memcache.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L164) · [apr_memcache.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_64982c7826ce7213"></a>
## `apr_memcache_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `max_servers` | `apr_uint16_t` | максимальное количество серверов |
| `flags` | `apr_uint32_t` | В настоящее время не используется |
| `mc` | `@@apr_memcache_t` | расположение нового клиентского object Memcache |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_memcache_t * * mc )
```

Создает новый клиентский object memcached.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_create`](../db.lm2#L598):**

```lm2
db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-448)

Источник: [apr_memcache.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L225) · [apr_memcache.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_603189dd797aa704"></a>
## `apr_memcache_decr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `@apr_uint32_t` | новое значение после уменьшения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )
```

Уменьшает значение

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_decr`](../db.lm2#L401):**

```lm2
db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1043)

Источник: [apr_memcache.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L355) · [apr_memcache.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7da03f3e2e1c21e3"></a>
## `apr_memcache_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )
```

Удаляет ключ с сервера

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_delete`](../db.lm2#L448):**

```lm2
db\apr_util\memcache_delete(input_mc input_key input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-889)

Источник: [apr_memcache.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L333) · [apr_memcache.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L339)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_77abd9a50fb77688"></a>
## `apr_memcache_disable_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `ms` | `@apr_memcache_server_t` | Сервер для отключения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Отключить сервер

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_disable_server`](../db.lm2#L523):**

```lm2
db\apr_util\memcache_disable_server(input_mc input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-283)

Источник: [apr_memcache.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L196) · [apr_memcache.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29c17075638c577f"></a>
## `apr_memcache_enable_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `ms` | `@apr_memcache_server_t` | Сервер для активации |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Позволяет снова использовать сервер

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_enable_server`](../db.lm2#L530):**

```lm2
db\apr_util\memcache_enable_server(input_mc input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-271)

Источник: [apr_memcache.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L187) · [apr_memcache.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L192)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_456f4df0fd1e0324"></a>
## `apr_memcache_find_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `host` | `const_char_ptr` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )
```

Находит object сервера на основе пары имя хоста/порт.

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова [`apr_memcache_find_server`](../db.lm2#L433):**

```lm2
db\apr_util\memcache_find_server(input_mc input_host input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-210)

Источник: [apr_memcache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L176) · [apr_memcache.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2b6d3fc64f9f5bce"></a>
## `apr_memcache_find_server_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `hash` | `const_apr_uint32_t` | Хешированное значение ключа |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )
```

Выбирает сервер на основе хеша

**Результат:** сервер, который контролирует указанный хэш

см.: apr_memcache_hash

**Форма вызова [`apr_memcache_find_server_hash`](../db.lm2#L384):**

```lm2
db\apr_util\memcache_find_server_hash(input_mc input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-149)

Источник: [apr_memcache.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L147) · [apr_memcache.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d170f44d549ae52"></a>
## `apr_memcache_find_server_hash_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `mc` | `@apr_memcache_t` | Пул серверов клиента кэша, из которого хеш ключа выбирает сервер. † |
| `hash` | `const_apr_uint32_t` | Хеш ключа кэша для выбора сервера. † |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )
```

выбор сервера, совместимого со стандартным клиентом Perl.

**Нативный результат:** `apr_memcache_server_t *`.

**Форма вызова [`apr_memcache_find_server_hash_default`](../db.lm2#L236):**

```lm2
db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-160)

Источник: [apr_memcache.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L157) · [apr_memcache.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7faa0608d08e93a9"></a>
## `apr_memcache_getp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `p` | `@apr_pool_t` | Бассейн для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@@char` | местоположение выделенного значения |
| `len` | `@apr_size_t` | длина данных на эстафете |
| `flags` | `@apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Получает значение с сервера, распределяя значение из p

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_getp`](../db.lm2#L563):**

```lm2
db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-757)

Источник: [apr_memcache.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L237) · [apr_memcache.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8c3eacb21d55add6"></a>
## `apr_memcache_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `data` | `const_char_ptr` | Данные, подлежащие хешированию |
| `data_len` | `const_apr_size_t` | Длина данных для использования |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )
```

Создает хэш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами memcached.

**Результат:** crc32 хеш данных

**Форма вызова [`apr_memcache_hash`](../db.lm2#L465):**

```lm2
db\apr_util\memcache_hash(input_mc input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-566)

Источник: [apr_memcache.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L121) · [apr_memcache.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_794037e333283ba7"></a>
## `apr_memcache_hash_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const_char_ptr` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const_apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Чистый хеш CRC32. Используется некоторыми клиентами.

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_memcache_hash_crc32`](../db.lm2#L213):**

```lm2
db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-542)

Источник: [apr_memcache.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L133) · [apr_memcache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9653edc442fba7e"></a>
## `apr_memcache_hash_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const_char_ptr` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const_apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

хэш, совместимый со стандартным клиентом Perl.

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_memcache_hash_default`](../db.lm2#L221):**

```lm2
db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-556)

Источник: [apr_memcache.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L140) · [apr_memcache.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85cb906e34078fa8"></a>
## `apr_memcache_incr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, на которое нужно увеличить |
| `nv` | `@apr_uint32_t` | новое значение после увеличения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )
```

Увеличивает значение

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_incr`](../db.lm2#L417):**

```lm2
db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1028)

Источник: [apr_memcache.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L343) · [apr_memcache.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L350)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b2fee75698c739e2"></a>
## `apr_memcache_multgetp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `temp_pool` | `@apr_pool_t` | Пул, используемый для временных выделений. Может быть очищен внутри этого вызова. |
| `data_pool` | `@apr_pool_t` | Пул, используемый для распределения данных для возвращаемых значений. |
| `values` | `@apr_hash_t` | хэш apr_memcache_value_t, ключевой string, содержит результат вызова multiget. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_multgetp ( apr_memcache_t * mc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Получает несколько значений с сервера, распределяя значения из p

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_multgetp`](../db.lm2#L581):**

```lm2
db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1206)

Источник: [apr_memcache.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L267) · [apr_memcache.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L277)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_72ee629275c2064b"></a>
## `apr_memcache_replace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const_apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Заменяет значение по ключу на сервере

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ не существовал на сервере.

**Форма вызова [`apr_memcache_replace`](../db.lm2#L499):**

```lm2
db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-721)

Источник: [apr_memcache.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L316) · [apr_memcache.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L327)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b395613eb883ed7"></a>
## `apr_memcache_server_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `host` | `const_char_ptr` | имя хоста сервера |
| `port` | `apr_port_t` | порт сервера |
| `min` | `apr_uint32_t` | минимальное количество клиентских socket для открытия |
| `smax` | `apr_uint32_t` | мягкое максимальное количество клиентских подключений для открытия |
| `max` | `apr_uint32_t` | жесткое максимальное количество клиентских подключений |
| `ttl` | `apr_uint32_t` | время жизни в микросекундах клиентского соединения |
| `ns` | `@@apr_memcache_server_t` | расположение нового object сервера |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_memcache_server_t * * ns )
```

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

**Нативный результат:** `apr_status_t`.

см.: apr_reslist_create

**Форма вызова [`apr_memcache_server_create`](../db.lm2#L623):**

```lm2
db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-399)

Источник: [apr_memcache.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L204) · [apr_memcache.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7c4ba6470f4f3f72"></a>
## `apr_memcache_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const_apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_set`](../db.lm2#L510):**

```lm2
db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-691)

Источник: [apr_memcache.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L282) · [apr_memcache.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8980fbd56ecd6fa2"></a>
## `apr_memcache_stats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ms` | `@apr_memcache_server_t` | сервер для запроса |
| `p` | `@apr_pool_t` | Пул для выделения ответа из |
| `stats` | `@@apr_memcache_stats_t` | расположение новой structure статистики |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_stats ( apr_memcache_server_t * ms , apr_pool_t * p , apr_memcache_stats_t * * stats )
```

Запросить сервер для получения статистики

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_stats`](../db.lm2#L355):**

```lm2
db\apr_util\memcache_stats(input_ms input_p input_stats)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1687)

Источник: [apr_memcache.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L427) · [apr_memcache.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_04c4c2555bbefdf2"></a>
## `apr_memcache_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ms` | `@apr_memcache_server_t` | сервер для запроса |
| `p` | `@apr_pool_t` | Пул для выделения ответа из |
| `baton` | `@@char` | место для хранения string версии сервера |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_version ( apr_memcache_server_t * ms , apr_pool_t * p , char * * baton )
```

Запросить версию сервера

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_version`](../db.lm2#L370):**

```lm2
db\apr_util\memcache_version(input_ms input_p input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_memcache.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1059)

Источник: [apr_memcache.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L367) · [apr_memcache.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L374)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9e37ab8e8043b221"></a>
## `apr_optional_hook_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const_char_ptr` | Название крючка |
| `pfn` | `apr_optional_hook_add_pfn_callback` | pointer на function, которая будет вызвана |
| `aszPre` | `const_char_ptr_const_ptr` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны предшествовать этому |
| `aszSucc` | `const_char_ptr_const_ptr` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны следовать за этим |
| `nOrder` | `int` | integer, определяющее порядок перед соблюдением aszPre и aszSucc (например, HOOK_MIDDLE) |

```c
APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )
```

function для реализации макроса APR_OPTIONAL_HOOK

**Нативный результат:** `void`.

см.: APR_OPTIONAL_HOOK

**Форма вызова [`apr_optional_hook_add`](../os.lm2#L1888):**

```lm2
os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-339)

Источник: [apr_optional_hooks.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L35) · [apr_optional_hooks.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_46f0e26ed0b5aefd"></a>
## `apr_optional_hook_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const_char_ptr` | - имя function |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )
```

**Результат:** structure хука для данного хука

**Форма вызова [`apr_optional_hook_get`](../os.lm2#L1836):**

```lm2
os\apr_util\optional_hook_get(input_szName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_hooks.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-324)

Источник: [apr_optional_hooks.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L69) · [apr_optional_hooks.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a8a5d9888e0f0ac"></a>
## `apr_password_validate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `passwd` | `const_char_ptr` | Пароль для подтверждения |
| `hash` | `const_char_ptr` | Пароль для проверки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )
```

Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_password_validate`](../hash.lm2#L91):**

```lm2
hash\apr_util\password_validate(input_passwd input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_passwd.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-192)

Источник: [apr_md5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L157) · [apr_md5.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_878aec08cbfda9c7"></a>
## `apr_queue_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@@apr_queue_t` | Новая queue |
| `queue_capacity` | `uint` | максимальный размер queue |
| `a` | `@apr_pool_t` | пул для выделения queue из |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_create ( apr_queue_t * * queue , unsigned int queue_capacity , apr_pool_t * a )
```

создать queue FIFO

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_create`](../seq.lm2#L1911):**

```lm2
seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-101)

Источник: [apr_queue.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L49) · [apr_queue.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ccd478834ba21042"></a>
## `apr_queue_interrupt_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_interrupt_all ( apr_queue_t * queue )
```

прервать все thread, блокирующиеся в этой queue.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_interrupt_all`](../seq.lm2#L2093):**

```lm2
seq\apr_util\queue_interrupt_all(input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-362)

Источник: [apr_queue.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L115) · [apr_queue.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cdbe1f6b87177fbf"></a>
## `apr_queue_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_pop ( apr_queue_t * queue , void * * data )
```

вытащить/получить object из queue, блокируя, если queue уже пуста

**Результат:** APR_EINTR блокировка была прервана (повторите попытку) APR_EOF, если queue была завершена APR_SUCCESS при успешном извлечении

**Форма вызова [`apr_queue_pop`](../seq.lm2#L1811):**

```lm2
seq\apr_util\queue_pop(input_queue input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-261)

Источник: [apr_queue.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L70) · [apr_queue.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L79)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1b945eb1c646749e"></a>
## `apr_queue_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_push ( apr_queue_t * queue , void * data )
```

отправить/добавить object в queue, блокируя, если queue уже заполнена

**Результат:** APR_EINTR блокировка прервана (попробуйте еще раз) APR_EOF queue прекращена APR_SUCCESS при успешной отправке

**Форма вызова [`apr_queue_push`](../seq.lm2#L1787):**

```lm2
seq\apr_util\queue_push(input_queue input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-148)

Источник: [apr_queue.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L59) · [apr_queue.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abec617f584ee888"></a>
## `apr_queue_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `uint`.

```c
APU_DECLARE ( unsigned int ) apr_queue_size ( apr_queue_t * queue )
```

возвращает размер queue.

**Результат:** размер queue

предупреждение: это не потокобезопасно и предназначено для отчетности/мониторинга queue.

**Форма вызова [`apr_queue_size`](../seq.lm2#L2110):**

```lm2
seq\apr_util\queue_size(input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-251)

Источник: [apr_queue.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L105) · [apr_queue.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ac23af31f64b6cf7"></a>
## `apr_queue_term`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_term ( apr_queue_t * queue )
```

завершить queue, отправив прерывание всем блокирующим thread

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_term`](../seq.lm2#L2099):**

```lm2
seq\apr_util\queue_term(input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-379)

Источник: [apr_queue.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L122) · [apr_queue.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a50a9805998f358"></a>
## `apr_queue_trypop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypop ( apr_queue_t * queue , void * * data )
```

вытащить/получить object в queue, немедленно вернувшись, если queue пуста

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue пуста APR_EOF queue завершена APR_SUCCESS при успешном извлечении

**Форма вызова [`apr_queue_trypop`](../seq.lm2#L1820):**

```lm2
seq\apr_util\queue_trypop(input_queue input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-325)

Источник: [apr_queue.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L93) · [apr_queue.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1db793b2cc6401a6"></a>
## `apr_queue_trypush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypush ( apr_queue_t * queue , void * data )
```

нажать/добавить object в queue, немедленно вернувшись, если queue заполнена

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue заполнена APR_EOF queue завершена APR_SUCCESS при успешном нажатии

**Форма вызова [`apr_queue_trypush`](../seq.lm2#L1796):**

```lm2
seq\apr_util\queue_trypush(input_queue input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_queue.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-211)

Источник: [apr_queue.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L81) · [apr_queue.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L91)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02111ffbc879e844"></a>
## `apr_redis_add_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `server` | `@apr_redis_server_t` | Сервер для добавления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )
```

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

**Нативный результат:** `apr_status_t`.

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

**Форма вызова [`apr_redis_add_server`](../db.lm2#L17055):**

```lm2
db\redis\apr_util\redis_add_server(input_rc input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-143)

Источник: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0e1566f5fa06fc1"></a>
## `apr_redis_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `max_servers` | `apr_uint16_t` | максимальное количество серверов |
| `flags` | `apr_uint32_t` | В настоящее время не используется |
| `rc` | `@@apr_redis_t` | расположение нового клиентского object Redis |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_redis_t * * rc )
```

Создает новый клиентский object redisd.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_create`](../db.lm2#L16792):**

```lm2
db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-483)

Источник: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa565f194e81e59"></a>
## `apr_redis_decr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `@apr_uint32_t` | новое значение после уменьшения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Уменьшает значение

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_decr`](../db.lm2#L16888):**

```lm2
db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1403)

Источник: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58d75b1a88e7f02f"></a>
## `apr_redis_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )
```

Удаляет ключ с сервера

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_delete`](../db.lm2#L16928):**

```lm2
db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1030)

Источник: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a3d190135de4c7e"></a>
## `apr_redis_disable_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `rs` | `@apr_redis_server_t` | Сервер для отключения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Отключить сервер

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_disable_server`](../db.lm2#L17036):**

```lm2
db\redis\apr_util\redis_disable_server(input_rc input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-297)

Источник: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_adb2913a005881ce"></a>
## `apr_redis_enable_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `rs` | `@apr_redis_server_t` | Сервер для активации |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Позволяет снова использовать сервер

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_enable_server`](../db.lm2#L17043):**

```lm2
db\redis\apr_util\redis_enable_server(input_rc input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-285)

Источник: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6c9ccb4c518c0e89"></a>
## `apr_redis_find_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `host` | `const_char_ptr` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )
```

Находит object сервера на основе пары имя хоста/порт.

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова [`apr_redis_find_server`](../db.lm2#L16913):**

```lm2
db\redis\apr_util\redis_find_server(input_rc input_host input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-219)

Источник: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ea96f1bf90f2e84"></a>
## `apr_redis_find_server_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `hash` | `const_apr_uint32_t` | Хешированное значение ключа |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )
```

Выбирает сервер на основе хеша

**Результат:** сервер, который контролирует указанный хэш

см.: apr_redis_hash

**Форма вызова [`apr_redis_find_server_hash`](../db.lm2#L16871):**

```lm2
db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-158)

Источник: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a13472fb8435ba91"></a>
## `apr_redis_find_server_hash_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `rc` | `@apr_redis_t` | Пул серверов клиента кэша, из которого хеш ключа выбирает сервер. † |
| `hash` | `const_apr_uint32_t` | Хеш ключа кэша для выбора сервера. † |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )
```

выбор сервера, совместимого со стандартным клиентом Perl.

**Нативный результат:** `apr_redis_server_t *`.

**Форма вызова [`apr_redis_find_server_hash_default`](../db.lm2#L16775):**

```lm2
db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-169)

Источник: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f21095fc223f0872"></a>
## `apr_redis_getp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `p` | `@apr_pool_t` | Бассейн для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@@char` | местоположение выделенного значения |
| `len` | `@apr_size_t` | длина данных на эстафете |
| `flags` | `@apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Получает значение с сервера, распределяя значение из p

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_getp`](../db.lm2#L17006):**

```lm2
db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-938)

Источник: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b24fb25c54aac5c7"></a>
## `apr_redis_hash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `data` | `const_char_ptr` | Данные, подлежащие хешированию |
| `data_len` | `const_apr_size_t` | Длина данных для использования |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )
```

Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

**Результат:** crc32 хеш данных

**Форма вызова [`apr_redis_hash`](../db.lm2#L16945):**

```lm2
db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-603)

Источник: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4505ddcc0ec4daa8"></a>
## `apr_redis_hash_crc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const_char_ptr` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const_apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Чистый хеш CRC32. Используется некоторыми клиентами.

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_redis_hash_crc32`](../db.lm2#L16752):**

```lm2
db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-579)

Источник: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_960531d96badc468"></a>
## `apr_redis_hash_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const_char_ptr` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const_apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

хэш, совместимый со стандартным клиентом Perl.

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_redis_hash_default`](../db.lm2#L16760):**

```lm2
db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-593)

Источник: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ef8ec22de442f1ba"></a>
## `apr_redis_incr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, на которое нужно увеличить |
| `new_value` | `@apr_uint32_t` | новое значение после увеличения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Увеличивает значение

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_incr`](../db.lm2#L16897):**

```lm2
db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1397)

Источник: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_38172d803dec10d1"></a>
## `apr_redis_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@apr_redis_server_t` | сервер для запроса |
| `p` | `@apr_pool_t` | Пул для выделения ответа из |
| `baton` | `@@char` | место для хранения string ответа сервера INFO |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_info ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Запросить INFO сервера

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_info`](../db.lm2#L16849):**

```lm2
db\redis\apr_util\redis_info(input_rs input_p input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1159)

Источник: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6263fa623c9a745"></a>
## `apr_redis_multgetp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `temp_pool` | `@apr_pool_t` | Пул, используемый для временных выделений. Может быть очищен внутри этого вызова. |
| `data_pool` | `@apr_pool_t` | Пул, используемый для распределения данных для возвращаемых значений. |
| `values` | `@apr_hash_t` | хэш apr_redis_value_t, ключевой string, содержит результат вызова multiget. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_multgetp ( apr_redis_t * rc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Получает несколько значений с сервера, распределяя значения из p

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_multgetp`](../db.lm2#L17023):**

```lm2
db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1409)

Источник: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_11ab2d4c063bdbd4"></a>
## `apr_redis_ping`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@apr_redis_server_t` | Сервер для проверки связи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )
```

Пингует сервер

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_ping`](../db.lm2#L17066):**

```lm2
db\redis\apr_util\redis_ping(input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1112)

Источник: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_412f78c8ad3acb3e"></a>
## `apr_redis_server_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `host` | `const_char_ptr` | имя хоста сервера |
| `port` | `apr_port_t` | порт сервера |
| `min` | `apr_uint32_t` | минимальное количество клиентских socket для открытия |
| `smax` | `apr_uint32_t` | мягкое максимальное количество клиентских подключений для открытия |
| `max` | `apr_uint32_t` | жесткое максимальное количество клиентских подключений |
| `ttl` | `apr_uint32_t` | время жизни в микросекундах клиентского соединения |
| `rwto` | `apr_uint32_t` | значение timeout чтения/записи в секундах клиентского соединения |
| `ns` | `@@apr_redis_server_t` | расположение нового object сервера |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_uint32_t rwto , apr_redis_server_t * * ns )
```

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

**Нативный результат:** `apr_status_t`.

см.: apr_reslist_create

**Форма вызова [`apr_redis_server_create`](../db.lm2#L16819):**

```lm2
db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-425)

Источник: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_80c8ecce28d0e018"></a>
## `apr_redis_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const_apr_size_t` | длина данных на эстафете |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_set`](../db.lm2#L16964):**

```lm2
db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-639)

Источник: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a2ec092cfb05510"></a>
## `apr_redis_setex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const_char_ptr` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const_apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_setex`](../db.lm2#L16985):**

```lm2
db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-740)

Источник: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_583fa44a8e49f382"></a>
## `apr_redis_stats`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@apr_redis_server_t` | сервер для запроса |
| `p` | `@apr_pool_t` | Пул для выделения ответа из |
| `stats` | `@@apr_redis_stats_t` | расположение новой structure статистики |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_stats ( apr_redis_server_t * rs , apr_pool_t * p , apr_redis_stats_t * * stats )
```

Запросить сервер для получения статистики

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_stats`](../db.lm2#L16834):**

```lm2
db\redis\apr_util\redis_stats(input_rs input_p input_stats)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1520)

Источник: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dba297c8f4325cd"></a>
## `apr_redis_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@apr_redis_server_t` | сервер для запроса |
| `p` | `@apr_pool_t` | Пул для выделения ответа из |
| `baton` | `@@char` | место для хранения string версии сервера |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_version ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Запросить версию сервера

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_version`](../db.lm2#L16857):**

```lm2
db\redis\apr_util\redis_version(input_rs input_p input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_redis.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1221)

Источник: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7721f189dbafa6bc"></a>
## `apr_reslist_acquire`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@@` | Адрес, по которому будет храниться pointer на ресурс. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_acquire ( apr_reslist_t * reslist , void * * resource )
```

Извлеките ресурс из списка, при необходимости создав новый. Если мы достигли максимального количества ресурсов, мы заблокируем их до тех пор, пока один из них не станет доступным.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_acquire`](../seq.lm2#L1882):**

```lm2
seq\apr_util\reslist_acquire(input_reslist input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-330)

Источник: [apr_reslist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L110) · [apr_reslist.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d40a2e59ee3ad70"></a>
## `apr_reslist_acquired_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_reslist_acquired_count ( apr_reslist_t * reslist )
```

Возвращает количество невыплаченных ресурсов.

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_reslist_acquired_count`](../seq.lm2#L2141):**

```lm2
seq\apr_util\reslist_acquired_count(input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-439)

Источник: [apr_reslist.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L138) · [apr_reslist.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c984ed69b916d02"></a>
## `apr_reslist_cleanup_order_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `mode` | `apr_uint32_t` | Режим порядка очистки  APR_RESLIST_CLEANUP_DEFAULT порядок очистки пула по умолчанию APR_RESLIST_CLEANUP_FIRST использовать предварительную очистку пула |

```c
APU_DECLARE ( void ) apr_reslist_cleanup_order_set ( apr_reslist_t * reslist , apr_uint32_t mode )
```

Установите порядок очистки списка переписок. Если используется APR_RESLIST_CLEANUP_FIRST, деструкторы будут вызываться перед уничтожением дочерних пулов пула, использованного для создания списка ресурсов. Это позволяет явно уничтожать дочерние пулы внутри деструкторов reslist.

**Нативный результат:** `void`.

**Форма вызова [`apr_reslist_cleanup_order_set`](../seq.lm2#L1847):**

```lm2
seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-470)

Источник: [apr_reslist.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L161) · [apr_reslist.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ae5ebb2e4509d7b5"></a>
## `apr_reslist_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@@apr_reslist_t` | Адрес, по которому будет храниться pointer на новый список ресурсов. |
| `min` | `int` | Допускается минимальное количество доступных ресурсов. Zero создает новые ресурсы только тогда, когда это необходимо. |
| `smax` | `int` | Ресурсы будут уничтожены во время обслуживания списка ресурсов, чтобы соответствовать этому максимальному ограничению, по мере истечения срока их действия (достижения срока жизни). |
| `hmax` | `int` | Абсолютный максимальный предел общего количества ресурсов. |
| `ttl` | `apr_interval_time_t` | Если ненулевое значение, задает максимальное время в микросекундах, в течение которого неиспользуемый ресурс действителен.  Любой ресурс, превысивший это время, будет уничтожен либо при обнаружении apr_reslist_acquire(), либо во время обслуживания пересписка. |
| `con` | `apr_reslist_constructor` | Подпрограмма-конструктор, вызываемая для создания нового ресурса. |
| `de` | `apr_reslist_destructor` | Процедура деструктора, вызываемая для уничтожения ресурса с истекшим сроком действия. |
| `params` | `@` | Передано конструктору и деконструктору |
| `pool` | `@apr_pool_t` | Пул, из которого будет создан этот список ресурсов. Также тот же пул, который передается в процедуры конструктора и деструктора. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_create ( apr_reslist_t * * reslist , int min , int smax , int hmax , apr_interval_time_t ttl , apr_reslist_constructor con , apr_reslist_destructor de , void * params , apr_pool_t * pool )
```

Создайте новый список ресурсов со следующими parameter: Если APR был скомпилирован без поддержки thread, hmax будет автоматически установлен на 1, а значения min и smax будут принудительно установлены на 1 для любого ненулевого значения.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_create`](../seq.lm2#L1943):**

```lm2
seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-255)

Источник: [apr_reslist.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L66) · [apr_reslist.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d49dd64f5abbecab"></a>
## `apr_reslist_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Сопротивление, которое нужно уничтожить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_destroy ( apr_reslist_t * reslist )
```

Уничтожить данный список ресурсов и все ресурсы, контролируемые этим списком. FIXME: Следует ли блокировать до тех пор, пока не станут доступны все ресурсы, или, может быть, просто уничтожить все свободные, или, может быть, уничтожить их, даже если они могут использоваться чем-то другим? В настоящее время она будет прервана, если есть ресурсы, которые не были освобождены, поэтому предполагается, что все ресурсы были добавлены в список до вызова этой function.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_destroy`](../seq.lm2#L2124):**

```lm2
seq\apr_util\reslist_destroy(input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-325)

Источник: [apr_reslist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L97) · [apr_reslist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L108)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a292ae0fc583572"></a>
## `apr_reslist_invalidate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@` | Ресурс, который следует признать недействительным. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_invalidate ( apr_reslist_t * reslist , void * resource )
```

Сделайте недействительным ресурс в пуле – например. соединение с базой данных, которое возвращает ошибку "lost connection" и не может быть восстановлено. Используйте это вместо apr_reslist_release, если ресурс плохой.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_invalidate`](../seq.lm2#L1861):**

```lm2
seq\apr_util\reslist_invalidate(input_reslist input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-454)

Источник: [apr_reslist.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L144) · [apr_reslist.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_07e13cec6174dec1"></a>
## `apr_reslist_maintain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_maintain ( apr_reslist_t * reslist )
```

Выполните плановое обслуживание списка ресурсов. Этот вызов может создать экземпляр новых ресурсов или истечь срок действия старых ресурсов.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_maintain`](../seq.lm2#L2131):**

```lm2
seq\apr_util\reslist_maintain(input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-178)

Источник: [apr_reslist.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L154) · [apr_reslist.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L159)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c913bd736cb83e6"></a>
## `apr_reslist_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@` | Ресурс для возврата в список. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_release ( apr_reslist_t * reslist , void * resource )
```

Верните ресурс обратно в список доступных ресурсов.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_release`](../seq.lm2#L1868):**

```lm2
seq\apr_util\reslist_release(input_reslist input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-414)

Источник: [apr_reslist.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L121) · [apr_reslist.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5fe60ccf3a413a16"></a>
## `apr_reslist_timeout_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `timeout` | `apr_interval_time_t` | timeout ожидания. Ноль ждет вечно. |

```c
APU_DECLARE ( void ) apr_reslist_timeout_set ( apr_reslist_t * reslist , apr_interval_time_t timeout )
```

Установите timeout, в течение которого сбор будет ждать свободного ресурса при превышении максимального количества ресурсов.

**Нативный результат:** `void`.

**Форма вызова [`apr_reslist_timeout_set`](../seq.lm2#L1832):**

```lm2
seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_reslist.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-433)

Источник: [apr_reslist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L129) · [apr_reslist.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1c80865e12352976"></a>
## `apr_rmm_addr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

**Тип результата LMX:** `@`.

```c
APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Получить физический адрес перемещаемого выделения memory.

**Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

**Форма вызова [`apr_rmm_addr_get`](../os.lm2#L4443):**

```lm2
os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-434)

Источник: [apr_rmm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L111) · [apr_rmm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e3e9a267d77b5f92"></a>
## `apr_rmm_attach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@@apr_rmm_t` | Перемещаемый блок memory |
| `lock` | `@apr_anylock_t` | apr_anylock_t соответствующего type замка. |
| `membuf` | `@` | Блок перемещаемой memory уже под управлением |
| `cont` | `@apr_pool_t` | Пул для локального хранения и управления. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_attach ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_pool_t * cont )
```

Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_attach`](../os.lm2#L4528):**

```lm2
os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-281)

Источник: [apr_rmm.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L66) · [apr_rmm.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_550e422b805d0719"></a>
## `apr_rmm_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_calloc`](../os.lm2#L4456):**

```lm2
os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-330)

Источник: [apr_rmm.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L97) · [apr_rmm.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eee75ff7cdc2c0b"></a>
## `apr_rmm_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory для уничтожения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )
```

Уничтожить управляемый блок memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_destroy`](../os.lm2#L4539):**

```lm2
os\memory\apr_util\rmm_destroy(input_rmm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-248)

Источник: [apr_rmm.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L60) · [apr_rmm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_648e56c36331dad3"></a>
## `apr_rmm_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory, от которого можно отсоединиться. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )
```

Отсоединиться от управляемого блока memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_detach`](../os.lm2#L4545):**

```lm2
os\memory\apr_util\rmm_detach(input_rmm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-301)

Источник: [apr_rmm.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L76) · [apr_rmm.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36ebf50e001f6120"></a>
## `apr_rmm_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_free`](../os.lm2#L4430):**

```lm2
os\memory\apr_util\rmm_free(input_rmm input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-386)

Источник: [apr_rmm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L104) · [apr_rmm.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b15de209146a276e"></a>
## `apr_rmm_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@@apr_rmm_t` | Перемещаемый блок memory |
| `lock` | `@apr_anylock_t` | apr_anylock_t соответствующего type замка или NULL, если lock не требуется. |
| `membuf` | `@` | Блок перемещаемой memory, которым нужно управлять. |
| `memsize` | `apr_size_t` | Размер перемещаемого блока memory, которым нужно управлять. |
| `cont` | `@apr_pool_t` | Пул для локального хранения и управления. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_init ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_size_t memsize , apr_pool_t * cont )
```

Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_init`](../os.lm2#L4511):**

```lm2
os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-213)

Источник: [apr_rmm.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L45) · [apr_rmm.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_79be1dcd7b38e37c"></a>
## `apr_rmm_malloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Выделить memory из блока перемещаемой memory.

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_malloc`](../os.lm2#L4463):**

```lm2
os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-307)

Источник: [apr_rmm.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L82) · [apr_rmm.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c25aa7678e28dd85"></a>
## `apr_rmm_offset_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `@` | Физический адрес для преобразования в offset |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )
```

Вычислить offset перемещаемого выделения memory

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_offset_get`](../os.lm2#L4476):**

```lm2
os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-441)

Источник: [apr_rmm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L119) · [apr_rmm.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eba4e2407d9643f6"></a>
## `apr_rmm_overhead_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Желаемое количество регионов alloc/calloc |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )
```

Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_rmm_overhead_get`](../os.lm2#L4417):**

```lm2
os\memory\apr_util\rmm_overhead_get(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-451)

Источник: [apr_rmm.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L126) · [apr_rmm.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0a88c3024ebeec0"></a>
## `apr_rmm_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `@` | memory allocation для перераспределения |
| `reqsize` | `apr_size_t` | Новый размер |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_realloc ( apr_rmm_t * rmm , void * entity , apr_size_t reqsize )
```

Перераспределить memory из блока перемещаемой memory.

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_realloc`](../os.lm2#L4491):**

```lm2
os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_rmm.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-354)

Источник: [apr_rmm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L89) · [apr_rmm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3631c9a235488a1"></a>
## `apr_sdbm_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных, которую нужно закрыть |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )
```

Закройте файл sdbm, ранее открытый apr_sdbm_open.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_close`](../db.lm2#L856):**

```lm2
db\apr_util\sdbm_close(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-181)

Источник: [apr_sdbm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L90) · [apr_sdbm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_51e17f8493138e3d"></a>
## `apr_sdbm_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `const_apr_sdbm_datum_t` | Ключевые данные record, которую нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )
```

Удаление значения record sdbm по ключу Удаление несуществующей record не является ошибкой.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_delete`](../db.lm2#L710):**

```lm2
db\apr_util\sdbm_delete(input_db input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-218)

Источник: [apr_sdbm.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L143) · [apr_sdbm.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L149)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_03c75b7017e169b0"></a>
## `apr_sdbm_fetch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `value` | `@apr_sdbm_datum_t` | Данные значения, полученные для этой record |
| `key` | `apr_sdbm_datum_t` | Ключевые данные для поиска этой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_fetch ( apr_sdbm_t * db , apr_sdbm_datum_t * value , apr_sdbm_datum_t key )
```

Получить значение record sdbm по ключу

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_fetch`](../db.lm2#L763):**

```lm2
db\apr_util\sdbm_fetch(input_db input_value input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-186)

Источник: [apr_sdbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L119) · [apr_sdbm.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L125)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95d188689366ea65"></a>
## `apr_sdbm_firstkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `@apr_sdbm_datum_t` | Ключевые данные первой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Получить первый ключ record из базы данных. Возвращенные ключи не упорядочены. Чтобы просмотреть список ключей для sdbm, открытого с помощью APR_SHARELOCK, вызывающая сторона должна использовать apr_sdbm_lock до получения первой record и удерживать lock до последнего вызова apr_sdbm_nextkey.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_firstkey`](../db.lm2#L741):**

```lm2
db\apr_util\sdbm_firstkey(input_db input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-405)

Источник: [apr_sdbm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L152) · [apr_sdbm.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1a689573b3ef2860"></a>
## `apr_sdbm_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для lock |
| `type` | `int` | type замка  APR_FLOCK_SHARED APR_FLOCK_EXCLUSIVE |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )
```

lock базы данных sdbm для одновременного выполнения нескольких операций. Вызовы apr_sdbm_lock могут быть вложенными. Все function apr_sdbm выполняют неявную lock. Поскольку lock APR_FLOCK_SHARED нельзя перенести переносимо на lock APR_FLOCK_EXCLUSIVE, вызовы apr_sdbm_store и apr_sdbm_delete завершатся неудачно, если lock APR_FLOCK_SHARED удерживается. Вызов apr_sdbm_lock требует, чтобы база данных была открыта со значением режима APR_SHARELOCK.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_lock`](../db.lm2#L726):**

```lm2
db\apr_util\sdbm_lock(input_db input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm_lock.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-25)

Источник: [apr_sdbm.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L96) · [apr_sdbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d0f48b2143b074c"></a>
## `apr_sdbm_nextkey`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `@apr_sdbm_datum_t` | Ключевые данные следующей record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Получить следующий ключ record из sdbm

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_nextkey`](../db.lm2#L748):**

```lm2
db\apr_util\sdbm_nextkey(input_db input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-427)

Источник: [apr_sdbm.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L163) · [apr_sdbm.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L168)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bb49cc1a685f934"></a>
## `apr_sdbm_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@@apr_sdbm_t` | Недавно открытая база данных |
| `name` | `const_char_ptr` | Файл sdbm, который нужно открыть |
| `mode` | `apr_int32_t` | Значения flag (flag APR_READ и APR_BINARY являются неявными)  APR_WRITE открыть для доступа read-write APR_CREATE создать sdbm, если он не существует APR_TRUNCATE очистить содержимое sdbm APR_EXCL не удалось для APR_CREATE, если файл существует APR_DELONCLOSE удалить sdbm при закрытии APR_SHARELOCK поддерживает блокировку процесса/машины |
| `perms` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `p` | `@apr_pool_t` | Пул, который будет использоваться при создании sdbm |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )
```

Откройте базу данных sdbm по имени файла. Имя sdbm не является настоящим именем файла, поскольку sdbm добавляет суффиксы для отдельных файлов данных и индексных файлов.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_open`](../db.lm2#L835):**

```lm2
db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-171)

Источник: [apr_sdbm.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L68) · [apr_sdbm.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abf2b51056f12322"></a>
## `apr_sdbm_rdonly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для тестирования |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )
```

Возвращает true, если база данных sdbm открыта для доступа read-only.

**Нативный результат:** `int`.

**Форма вызова [`apr_sdbm_rdonly`](../db.lm2#L872):**

```lm2
db\apr_util\sdbm_rdonly(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-577)

Источник: [apr_sdbm.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L170) · [apr_sdbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef53e8a725c1929"></a>
## `apr_sdbm_store`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `apr_sdbm_datum_t` | Ключевые данные для хранения этой record |
| `value` | `apr_sdbm_datum_t` | Значение, которое нужно сохранить в этой record. |
| `opt` | `int` | method, используемый для хранения record  APR_SDBM_INSERT возвращает ошибку, если record существует. APR_SDBM_REPLACE перезаписывает любую существующую record для ключа. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_store ( apr_sdbm_t * db , apr_sdbm_datum_t key , apr_sdbm_datum_t value , int opt )
```

Сохраните значение record sdbm по ключу

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_store`](../db.lm2#L697):**

```lm2
db\apr_util\sdbm_store(input_db input_key input_value input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-244)

Источник: [apr_sdbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L129) · [apr_sdbm.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a72d9ada74410c64"></a>
## `apr_sdbm_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для разблокировки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )
```

Снимите lock sdbm, ранее полученную apr_sdbm_lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_unlock`](../db.lm2#L862):**

```lm2
db\apr_util\sdbm_unlock(input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sdbm_lock.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-71)

Источник: [apr_sdbm.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L113) · [apr_sdbm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2aaf8354e842b63b"></a>
## `apr_sha1_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clear` | `const_char_ptr` | Открытый пароль |
| `len` | `int` | Длина открытого текста пароля |
| `out` | `@char` | Зашифрованный/закодированный пароль |

```c
APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )
```

Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

**Нативный результат:** `void`.

Примечание. Поддержка SHA1 полезна для целей миграции, но она менее безопасна, чем format пароля Apache, поскольку format пароля Apache (MD5) использует случайную соль из восьми символов для генерации одного из многих возможных хэшей для одного и того же пароля.  Netscape использует простой SHA1 без соли, поэтому один и тот же пароль всегда будет генерировать один и тот же хэш, что упрощает взлом, поскольку пространство поиска меньше.

**Форма вызова [`apr_sha1_base64`](../hash.lm2#L133):**

```lm2
hash\apr_util\sha1_base64(input_clear input_len input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_sha1.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-348)

Источник: [apr_sha1.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L67) · [apr_sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b728ed9a844c0ca4"></a>
## `apr_sha1_final`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `unsigned_char_array_APR_SHA1_DIGESTSIZE` | output buffer, в котором будет храниться дайджест |
| `context` | `@apr_sha1_ctx_t` | context для завершения |

```c
APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )
```

Завершить расчет дайджеста SHA.

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_final`](../hash.lm2#L358):**

```lm2
hash\apr_util\sha1_final(input_digest input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_sha1.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-313)

Источник: [apr_sha1.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L109) · [apr_sha1.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9c1da02650e06b80"></a>
## `apr_sha1_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA для инициализации. |

```c
APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )
```

Инициализируйте дайджест SHA.

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_init`](../hash.lm2#L444):**

```lm2
hash\apr_util\sha1_init(input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_sha1.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-206)

Источник: [apr_sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L84) · [apr_sha1.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2de77e29514fb87"></a>
## `apr_sha1_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA1 для обновления. |
| `input` | `const_char_ptr` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `uint` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )
```

Обновите дайджест SHA.

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_update`](../hash.lm2#L276):**

```lm2
hash\apr_util\sha1_update(input_context input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_sha1.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-259)

Источник: [apr_sha1.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L90) · [apr_sha1.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f73327a5e4540cbf"></a>
## `apr_sha1_update_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA1 для обновления. |
| `input` | `const_uchar_ptr` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `uint` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )
```

Обновите дайджест SHA двоичными данными.

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_update_binary`](../hash.lm2#L290):**

```lm2
hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_sha1.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-220)

Источник: [apr_sha1.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L99) · [apr_sha1.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f68c5b92d62ea62e"></a>
## `apr_siphash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_void_ptr` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |
| `c` | `uint` | Количество раундов сжатия |
| `d` | `uint` | Количество раундов финализации |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash`](../hash.lm2#L202):**

```lm2
hash\apr_util\siphash(input_src input_len input_key input_c input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-98)

Источник: [apr_siphash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L60) · [apr_siphash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8188a964af2c756b"></a>
## `apr_siphash24`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_void_ptr` | Сообщение для хеширования |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash24`](../hash.lm2#L171):**

```lm2
hash\apr_util\siphash24(input_src input_len input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-131)

Источник: [apr_siphash.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L92) · [apr_siphash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f7bcfdebf05b8cca"></a>
## `apr_siphash24_auth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | output buffer (или MAC) |
| `src` | `const_void_ptr` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |

```c
APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash24_auth`](../hash.lm2#L377):**

```lm2
hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-152)

Источник: [apr_siphash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L103) · [apr_siphash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a5eeb223edae854"></a>
## `apr_siphash48`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_void_ptr` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash48`](../hash.lm2#L181):**

```lm2
hash\apr_util\siphash48(input_src input_len input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-161)

Источник: [apr_siphash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L118) · [apr_siphash.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_806be4195b2a6f08"></a>
## `apr_siphash48_auth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | output buffer (или MAC) |
| `src` | `const_void_ptr` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |

```c
APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash48_auth`](../hash.lm2#L389):**

```lm2
hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-188)

Источник: [apr_siphash.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L129) · [apr_siphash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e9ac09439bcd11b0"></a>
## `apr_siphash_auth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | output buffer (или MAC) |
| `src` | `const_void_ptr` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | secret key |
| `c` | `uint` | Количество раундов сжатия |
| `d` | `uint` | Количество раундов финализации |

```c
APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash_auth`](../hash.lm2#L412):**

```lm2
hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_siphash.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-121)

Источник: [apr_siphash.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L74) · [apr_siphash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_43bcca599d1a80e1"></a>
## `apr_strmatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `@const_apr_strmatch_pattern` | Узор |
| `s` | `const_char_ptr` | string, в которой нужно искать шаблон |
| `slen` | `apr_size_t` | Длина s (исключая нулевой терминатор) |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )
```

Поиск предварительно скомпилированного шаблона в string

**Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

**Форма вызова [`apr_strmatch`](../text.lm2#L9066):**

```lm2
text\search\apr_util\strmatch(input_pattern input_s input_slen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strmatch.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L53) · [apr_strmatch.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L61)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e7359a2f60634b1"></a>
## `apr_strmatch_precompile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить шаблон |
| `s` | `const_char_ptr` | string шаблона |
| `case_sensitive` | `int` | Должно ли сопоставление быть чувствительным к регистру |

**Тип результата LMX:** `@const_apr_strmatch_pattern`.

```c
APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )
```

Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

**Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

**Форма вызова [`apr_strmatch_precompile`](../text.lm2#L9050):**

```lm2
text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_strmatch.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=ru#line-82)

Источник: [apr_strmatch.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L67) · [apr_strmatch.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_19c7d87691b5cabe"></a>
## `apr_text_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `hdr` | `@apr_text_header` | Текстовый заголовок, к которому нужно добавить |
| `text` | `const_char_ptr` | Новый текст для добавления |

```c
APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )
```

Добавить фрагмент текста в конец списка

**Нативный результат:** `void`.

**Форма вызова [`apr_text_append`](../document.lm2#L107220):**

```lm2
document\xml\apr_util\text_append(input_p input_hdr input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-572)

Источник: [apr_xml.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L71) · [apr_xml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_204596c318ad5316"></a>
## `apr_thread_pool_busy_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )
```

Получить текущее количество занятых thread

**Результат:** Количество занятых thread

**Форма вызова [`apr_thread_pool_busy_count`](../os.lm2#L10542):**

```lm2
os\thread\apr_util\thread_pool_busy_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-821)

Источник: [apr_thread_pool.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L165) · [apr_thread_pool.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bfd9d89b0197d32c"></a>
## `apr_thread_pool_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@@apr_thread_pool_t` | pointer, в котором возвращается вновь созданный object apr_thread_pool или NULL, если создание thread pool завершается неудачей. |
| `init_threads` | `apr_size_t` | Количество thread, которые будут созданы изначально. Это число также будет использоваться в качестве начального значения максимального количества простаивающих thread. |
| `max_threads` | `apr_size_t` | Максимальное количество thread, которые можно создать |
| `pool` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_create ( apr_thread_pool_t * * me , apr_size_t init_threads , apr_size_t max_threads , apr_pool_t * pool )
```

Создать thread pool

**Результат:** APR_SUCCESS, если thread pool был создан успешно. В противном случае error code.

**Форма вызова [`apr_thread_pool_create`](../os.lm2#L10521):**

```lm2
os\thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-413)

Источник: [apr_thread_pool.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L66) · [apr_thread_pool.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_88df12da0f7d12c4"></a>
## `apr_thread_pool_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | Пул потоков с рабочими потоками и ожидающими задачами для завершения. † |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )
```

Уничтожить thread pool и остановить все thread

**Результат:** APR_SUCCESS, если все thread остановлены.

**Форма вызова [`apr_thread_pool_destroy`](../os.lm2#L10622):**

```lm2
os\thread\apr_util\thread_pool_destroy(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-453)

Источник: [apr_thread_pool.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L82) · [apr_thread_pool.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fdc8f58edf28c2f"></a>
## `apr_thread_pool_idle_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )
```

Получить текущее количество простаивающих thread

**Результат:** Количество простаивающих thread

**Форма вызова [`apr_thread_pool_idle_count`](../os.lm2#L10549):**

```lm2
os\thread\apr_util\thread_pool_idle_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-826)

Источник: [apr_thread_pool.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L172) · [apr_thread_pool.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c0124367dbcfa6ba"></a>
## `apr_thread_pool_idle_max_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )
```

function доступа для максимального количества простаивающих thread

**Результат:** Текущее максимальное количество

**Форма вызова [`apr_thread_pool_idle_max_get`](../os.lm2#L10556):**

```lm2
os\thread\apr_util\thread_pool_idle_max_get(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-856)

Источник: [apr_thread_pool.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L221) · [apr_thread_pool.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7dbe38e14bd04a33"></a>
## `apr_thread_pool_idle_max_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `cnt` | `apr_size_t` | Число |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

function доступа для максимального количества простаивающих thread. Количество текущих простаивающих thread будет уменьшено до нового предела.

**Результат:** Количество остановленных thread.

**Форма вызова [`apr_thread_pool_idle_max_set`](../os.lm2#L10400):**

```lm2
os\thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-930)

Источник: [apr_thread_pool.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L179) · [apr_thread_pool.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_711e0dafd1334b8d"></a>
## `apr_thread_pool_idle_wait_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_interval_time_t`.

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_get ( apr_thread_pool_t * me )
```

**Нативный результат:** `apr_interval_time_t`.

**Форма вызова [`apr_thread_pool_idle_wait_get`](../os.lm2#L10531):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_get(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-862)

Источник: [apr_thread_pool.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258) · [apr_thread_pool.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L254)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63de5dbbfd2ba162"></a>
## `apr_thread_pool_idle_wait_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `timeout` | `apr_interval_time_t` | Число microseconds, которое idle thread ждёт перед самоудалением. |

**Тип результата LMX:** `apr_interval_time_t`.

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_set ( apr_thread_pool_t * me , apr_interval_time_t timeout )
```

**Нативный результат:** `apr_interval_time_t`.

**Форма вызова [`apr_thread_pool_idle_wait_set`](../os.lm2#L10385):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-938)

Источник: [apr_thread_pool.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248) · [apr_thread_pool.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L242) · [apr_thread_pool.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L243)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d53e43e5987cda07"></a>
## `apr_thread_pool_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `@` | parameter для function задачи |
| `priority` | `apr_byte_t` | Приоритет задачи. |
| `owner` | `@` | Владелец этой задачи. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_push ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Запланируйте задачу ниже задач с тем же приоритетом.

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_push`](../os.lm2#L10441):**

```lm2
os\thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-671)

Источник: [apr_thread_pool.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L88) · [apr_thread_pool.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b8f8bbae54ccd615"></a>
## `apr_thread_pool_schedule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `@` | parameter для function задачи |
| `time` | `apr_interval_time_t` | Время в микросекундах |
| `owner` | `@` | Владелец этой задачи. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_schedule ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_interval_time_t time , void * owner )
```

Запланируйте запуск задачи после задержки

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_schedule`](../os.lm2#L10472):**

```lm2
os\thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-680)

Источник: [apr_thread_pool.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L102) · [apr_thread_pool.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_509f92dc1b8e975e"></a>
## `apr_thread_pool_scheduled_tasks_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )
```

Получить текущее количество запланированных задач, ожидающих в queue.

**Результат:** Количество запланированных задач в queue

**Форма вызова [`apr_thread_pool_scheduled_tasks_count`](../os.lm2#L10563):**

```lm2
os\thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-811)

Источник: [apr_thread_pool.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L151) · [apr_thread_pool.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5cefbb7a8cf8eed5"></a>
## `apr_thread_pool_task_owner_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thd` | `@apr_thread_t` | thread выполняет задачу |
| `owner` | `@@` | pointer на получение владельца задачи. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )
```

Получить владельца задачи, которая в данный момент выполняется thread.

**Результат:** APR_SUCCESS, если владелец найден успешно

**Форма вызова [`apr_thread_pool_task_owner_get`](../os.lm2#L10501):**

```lm2
os\thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-995)

Источник: [apr_thread_pool.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L283) · [apr_thread_pool.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35a5859698f17857"></a>
## `apr_thread_pool_tasks_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `owner` | `@` | Владелец задачи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )
```

Отменить задачи, отправленные владельцем. Если в данный момент выполняется какая-либо задача от владельца, function будет вращаться до тех пор, пока задача не завершится.

**Результат:** APR_SUCCESS, если задача была успешно отменена

Примечание. function задачи не должна вызывать отмену, иначе function может зависнуть навсегда. function утверждает, если обнаруживает такой случай.

**Форма вызова [`apr_thread_pool_tasks_cancel`](../os.lm2#L10487):**

```lm2
os\thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-784)

Источник: [apr_thread_pool.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L132) · [apr_thread_pool.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2c3ffecdf6cda05"></a>
## `apr_thread_pool_tasks_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )
```

Получить текущее количество задач, ожидающих в queue

**Результат:** Количество задач в queue

**Форма вызова [`apr_thread_pool_tasks_count`](../os.lm2#L10570):**

```lm2
os\thread\apr_util\thread_pool_tasks_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-805)

Источник: [apr_thread_pool.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L144) · [apr_thread_pool.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b97b7bdca6125821"></a>
## `apr_thread_pool_tasks_high_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_high_count ( apr_thread_pool_t * me )
```

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_thread_pool_tasks_high_count`](../os.lm2#L10575):**

```lm2
os\thread\apr_util\thread_pool_tasks_high_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-838)

Источник: [apr_thread_pool.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203) · [apr_thread_pool.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L199)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3c84192d1f572ae8"></a>
## `apr_thread_pool_tasks_run_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_run_count ( apr_thread_pool_t * me )
```

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_thread_pool_tasks_run_count`](../os.lm2#L10580):**

```lm2
os\thread\apr_util\thread_pool_tasks_run_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-832)

Источник: [apr_thread_pool.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195) · [apr_thread_pool.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L191)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e23172f7a633e45b"></a>
## `apr_thread_pool_thread_max_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )
```

function доступа для максимального количества thread

**Результат:** Текущее максимальное количество

**Форма вызова [`apr_thread_pool_thread_max_get`](../os.lm2#L10587):**

```lm2
os\thread\apr_util\thread_pool_thread_max_get(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-949)

Источник: [apr_thread_pool.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L260) · [apr_thread_pool.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d3832a4be273cb2"></a>
## `apr_thread_pool_thread_max_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `cnt` | `apr_size_t` | Количество thread |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

function доступа для максимального количества thread.

**Результат:** Исходное максимальное количество thread

**Форма вызова [`apr_thread_pool_thread_max_set`](../os.lm2#L10408):**

```lm2
os\thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-958)

Источник: [apr_thread_pool.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L228) · [apr_thread_pool.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d8f0aadb4c652ec3"></a>
## `apr_thread_pool_threads_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )
```

Получить текущее количество thread

**Результат:** Общее количество thread

**Форма вызова [`apr_thread_pool_threads_count`](../os.lm2#L10594):**

```lm2
os\thread\apr_util\thread_pool_threads_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-816)

Источник: [apr_thread_pool.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L158) · [apr_thread_pool.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_419298c4e0b7c3a6"></a>
## `apr_thread_pool_threads_high_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_high_count ( apr_thread_pool_t * me )
```

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_thread_pool_threads_high_count`](../os.lm2#L10599):**

```lm2
os\thread\apr_util\thread_pool_threads_high_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-844)

Источник: [apr_thread_pool.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211) · [apr_thread_pool.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L207)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5265a2d5e74dc28a"></a>
## `apr_thread_pool_threads_idle_timeout_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_idle_timeout_count ( apr_thread_pool_t * me )
```

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_thread_pool_threads_idle_timeout_count`](../os.lm2#L10604):**

```lm2
os\thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-850)

Источник: [apr_thread_pool.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219) · [apr_thread_pool.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L215)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63c46f447c13c4e3"></a>
## `apr_thread_pool_threshold_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )
```

function доступа к порогу задач в queue для запуска нового thread.

**Результат:** Текущий порог

**Форма вызова [`apr_thread_pool_threshold_get`](../os.lm2#L10611):**

```lm2
os\thread\apr_util\thread_pool_threshold_get(input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-980)

Источник: [apr_thread_pool.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L276) · [apr_thread_pool.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0b4b73150f470152"></a>
## `apr_thread_pool_threshold_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `val` | `apr_size_t` | Порог числа ожидающих задач, выше которого пул может создать дополнительный рабочий поток. † |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )
```

function доступа к порогу задач в queue для запуска нового thread.

**Результат:** Исходный порог

**Форма вызова [`apr_thread_pool_threshold_set`](../os.lm2#L10421):**

```lm2
os\thread\apr_util\thread_pool_threshold_set(input_me input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-985)

Источник: [apr_thread_pool.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L267) · [apr_thread_pool.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9af599ef291c5f7b"></a>
## `apr_thread_pool_top`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `@` | parameter для function задачи |
| `priority` | `apr_byte_t` | Приоритет задачи. |
| `owner` | `@` | Владелец этой задачи. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_top ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Поставьте задачу выше задач с одинаковым приоритетом.

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_top`](../os.lm2#L10452):**

```lm2
os\thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_thread_pool.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-689)

Источник: [apr_thread_pool.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L117) · [apr_thread_pool.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e5d83a8f4dbb99d"></a>
## `apr_uri_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `uri` | `const_char_ptr` | URI для анализа |
| `uptr` | `@apr_uri_t` | apr_uri_t для заполнения. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )
```

Разберите заданный URI, заполните все предоставленные field structure apr_uri_t. Это устраняет необходимость многократного извлечения информации о хосте, порте, пути и запросе в модулях.

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова [`apr_uri_parse`](../net.lm2#L1085):**

```lm2
net\apr_util\uri_parse(input_p input_uri input_uptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_uri.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-722)

Источник: [apr_uri.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L150) · [apr_uri.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_91c7f4fd77a10eaf"></a>
## `apr_uri_parse_hostinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `hostinfo` | `const_char_ptr` | string Hostinfo для анализа |
| `uptr` | `@apr_uri_t` | apr_uri_t для заполнения. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )
```

Особый случай для анализа CONNECT: он поставляется только с частью информации о хосте.

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова [`apr_uri_parse_hostinfo`](../net.lm2#L1069):**

```lm2
net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_uri.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-916)

Источник: [apr_uri.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L162) · [apr_uri.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_83d297b6a90ebddd"></a>
## `apr_uri_port_of_scheme`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scheme_str` | `const_char_ptr` | string, содержащая текущую схему |

**Тип результата LMX:** `apr_port_t`.

```c
APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )
```

Возвращает порт по умолчанию для данной схемы. Распознаваемые схемы: http, ftp, https, gopher, wais, nntp, snews и prospero.

**Результат:** Порт по умолчанию для этой схемы

**Форма вызова [`apr_uri_port_of_scheme`](../net.lm2#L1053):**

```lm2
net\apr_util\uri_port_of_scheme(input_scheme_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_uri.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-73)

Источник: [apr_uri.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L121) · [apr_uri.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_264d6a2fe0d67480"></a>
## `apr_uri_unparse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `uptr` | `@const_apr_uri_t` | Все части uri |
| `flags` | `uint` | Как разобрать uri.  Один из:  APR_URI_UNP_OMITSITEPART Подавить "scheme://user\@site:port" APR_URI_UNP_OMITUSER            Просто пропустить пользователя APR_URI_UNP_OMITPASSWORD Просто пропустить пароль APR_URI_UNP_OMITUSERINFO Пропустить часть "user:password\@" APR_URI_UNP_REVEALPASSWORD Показать простой текстовый пароль (по умолчанию: показать XXXXXXXX) APR_URI_UNP_OMITPATHINFO        Показать только "scheme://user\@site:port" APR_URI_UNP_OMITQUERY Опустить "?queryarg" или "#fragment". |

**Тип результата LMX:** `@char`.

```c
APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )
```

Разобрать structure apr_uri_t на string URI. При необходимости отключите пароль из соображений безопасности.

**Результат:** URI как string

**Форма вызова [`apr_uri_unparse`](../net.lm2#L1105):**

```lm2
net\apr_util\uri_unparse(input_p input_uptr input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_uri.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-90)

Источник: [apr_uri.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L129) · [apr_uri.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbe994e41d96a8ff"></a>
## `apr_uuid_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | buffer, в который помещается отформатированная string UUID. Его длина должна быть не менее APR_UUID_FORMATTED_LENGTH + 1 bytes, чтобы содержать отформатированный UUID и нулевой терминатор. |
| `uuid` | `@const_apr_uuid_t` | UUID для форматирования. |

```c
APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )
```

Отформатируйте UUID в string, следуя стандартному format.

**Нативный результат:** `void`.

**Форма вызова [`apr_uuid_format`](../random.lm2#L261):**

```lm2
random\apr_util\uuid_format(input_buffer input_uuid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uuid.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-25)

Источник: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c7ce6e046291dd"></a>
## `apr_uuid_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uuid` | `@apr_uuid_t` | Полученный UUID |

```c
APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )
```

Создайте и верните (новый) UUID.

**Нативный результат:** `void`.

**Форма вызова [`apr_uuid_get`](../random.lm2#L271):**

```lm2
random\apr_util\uuid_get(input_uuid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [getuuid.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=ru#line-175)

Источник: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b97f96923644e7"></a>
## `apr_uuid_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uuid` | `@apr_uuid_t` | Полученный UUID |
| `uuid_str` | `const_char_ptr` | Отформатированный UUID |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )
```

Разобрать string стандартного format в UUID.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uuid_parse`](../random.lm2#L248):**

```lm2
random\apr_util\uuid_parse(input_uuid input_uuid_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [uuid.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-94)

Источник: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9754210f03d3130e"></a>
## `apr_xlate_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle перевода кодовой страницы, который нужно закрыть |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )
```

Закройте handle перевода кодовой страницы.

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_close`](../text.lm2#L9763):**

```lm2
text\unicode\apr_util\xlate_close(input_convset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [xlate.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-420) · [xlate.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-455)

Источник: [apr_xlate.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L149) · [apr_xlate.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_da7b3914d672e787"></a>
## `apr_xlate_conv_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inbuf` | `const_char_ptr` | Адрес исходного buffer |
| `inbytes_left` | `@apr_size_t` | Ввод: количество входных данных для перевода. Выход: количество входных данных, которые еще не переведены. |
| `outbuf` | `@char` | Адрес buffer назначения |
| `outbytes_left` | `@apr_size_t` | Входные данные: размер output buffer. Вывод: объем output buffer, который еще не использован. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )
```

Преобразование buffer текста из одной кодовой страницы в другую.

Возвращает APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).
Возвращает APR_INCOMPLETE, если input buffer заканчивается неполным многобайтовым символом.

Чтобы правильно завершить output buffer для некоторых кодировок многобайтового набора символов, необходимо выполнить окончательный вызов этой function после преобразования всей входной string, передав parameter inbuf и inbytes_left как NULL.  (Обратите внимание, что этот режим работает только начиная с версии 1.1.0 onward)

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_conv_buffer`](../text.lm2#L9709):**

```lm2
text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [xlate.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-283) · [xlate.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-446)

Источник: [apr_xlate.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L95) · [apr_xlate.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b72ba506e5089df"></a>
## `apr_xlate_conv_byte`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inchar` | `uchar` | Однобайтовый символ для преобразования. |

**Тип результата LMX:** `apr_int32_t`.

```c
APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )
```

Преобразование однобайтового символа из одной кодировки в другую.

**Нативный результат:** `apr_int32_t`.

предупреждение: это работает только при преобразовании однобайтовых наборов символов.
-1 будет возвращен, если преобразование невозможно выполнить.

**Форма вызова [`apr_xlate_conv_byte`](../text.lm2#L9735):**

```lm2
text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [xlate.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-409) · [xlate.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-440)

Источник: [apr_xlate.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L138) · [apr_xlate.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9932eefd88a9c5ec"></a>
## `apr_xlate_conv_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inchar` | `char` | Персонаж для конвертации |
| `outchar` | `char` | Преобразованный персонаж |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_char ( apr_xlate_t * convset , char inchar , char outchar )
```

Целью apr_xlate_conv_char является перевод одного символа за раз. Это необходимо написать осторожно, чтобы оно работало с наборами символов double-byte.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_conv_char`](../text.lm2#L9688):**

```lm2
text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L125) · [apr_xlate.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3adafe90012d66e6"></a>
## `apr_xlate_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@@apr_xlate_t` | handle, который будет заполнен этой function |
| `topage` | `const_char_ptr` | Имя целевой кодировки |
| `frompage` | `const_char_ptr` | Имя исходной кодировки |
| `pool` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )
```

Настройте преобразование текста из одной кодировки в другую.

Укажите APR_DEFAULT_CHARSET для одного из имен кодировки, чтобы указать кодировку исходного кода во время компиляции.  Это полезно, если в исходном коде есть литеральные string, которые необходимо перевести в соответствии с кодировкой исходного кода.
APR_DEFAULT_CHARSET бесполезен, если исходный код вызывающего объекта не был закодирован в той же кодировке, что и APR во время компиляции.

Укажите APR_LOCALE_CHARSET для одного из имен кодировки, чтобы указать кодировку текущей локали.

Возвращайте APR_EINVAL, если не удается получить конверт, или APR_ENOTIMPL, если перекодирование кодировки вообще недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_open`](../text.lm2#L9752):**

```lm2
text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [xlate.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-198) · [xlate.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-427)

Источник: [apr_xlate.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L41) · [apr_xlate.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_26558b64b2b7c8b6"></a>
## `apr_xlate_sb_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `onoff` | `@int` | Вывод: является ли преобразование однобайтовым или нет. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )
```

Узнайте, является ли указанное преобразование однобайтовым.

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_sb_get`](../text.lm2#L9722):**

```lm2
text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [xlate.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-277) · [xlate.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-435)

Источник: [apr_xlate.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L84) · [apr_xlate.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e46d889bb6962659"></a>
## `apr_xml_empty_elem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `@const_apr_xml_elem` | Элемент XML необходимо очистить. |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )
```

пустой элемент XML

**Результат:** string, которая хранилась в элементе XML

**Форма вызова [`apr_xml_empty_elem`](../document.lm2#L107262):**

```lm2
document\xml\apr_util\xml_empty_elem(input_p input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-976)

Источник: [apr_xml.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L298) · [apr_xml.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6d7106be78076d98"></a>
## `apr_xml_insert_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri_array` | `@apr_array_header_t` | array для вставки |
| `uri` | `const_char_ptr` | URI для вставки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )
```

верните index URI (существующий) или вставьте его и верните новый index

**Результат:** int index uri

**Форма вызова [`apr_xml_insert_uri`](../document.lm2#L107190):**

```lm2
document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-991)

Источник: [apr_xml.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L329) · [apr_xml.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36e7bcad6e0d9fe8"></a>
## `apr_xml_parse_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для распределения результатов анализа. |
| `parser` | `@@apr_xml_parser` | pointer на *parser (необходим для того, чтобы вызывающая function могла получить ошибки) при успешном завершении будет установлен в NULL. |
| `ppdoc` | `@@apr_xml_doc` | pointer на *apr_xml_doc (в котором содержатся результаты анализа) |
| `xmlfd` | `@apr_file_t` | Файл для чтения. |
| `buffer_length` | `apr_size_t` | Длина buffer, которая подойдет |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parse_file ( apr_pool_t * p , apr_xml_parser * * parser , apr_xml_doc * * ppdoc , apr_file_t * xmlfd , apr_size_t buffer_length )
```

Разобрать файл, создав xml_doc

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова [`apr_xml_parse_file`](../document.lm2#L107307):**

```lm2
document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-534)

Источник: [apr_xml.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L217) · [apr_xml.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6e55c2f95b75803"></a>
## `apr_xml_parser_convert_doc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `pdoc` | `@apr_xml_doc` | apr_xml_doc для конвертации. |
| `convset` | `@apr_xlate_t` | Дескриптор преобразования кодировки, применяемого к тексту разобранного документа XML. † |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_convert_doc ( apr_pool_t * p , apr_xml_doc * pdoc , apr_xlate_t * convset )
```

Преобразовать разобранное дерево в EBCDIC

**Результат:** Любые ошибки, обнаруженные при конвертации.

**Форма вызова [`apr_xml_parser_convert_doc`](../document.lm2#L107236):**

```lm2
document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-1067)

Источник: [apr_xml.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L342) · [apr_xml.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3692513054f2805c"></a>
## `apr_xml_parser_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для размещения parser и результатов синтаксического анализа. |

**Тип результата LMX:** `@apr_xml_parser`.

```c
APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )
```

Создайте parser XML.

**Результат:** Новый parser.

**Форма вызова [`apr_xml_parser_create`](../document.lm2#L107366):**

```lm2
document\xml\apr_util\xml_parser_create(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-403)

Источник: [apr_xml.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L210) · [apr_xml.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3281e187ff1818ce"></a>
## `apr_xml_parser_done`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@apr_xml_parser` | parser XML для анализа этих данных. |
| `pdoc` | `@@apr_xml_doc` | Полученная информация анализа. Может быть NULL, чтобы просто прекратить анализ без получения информации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )
```

Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

**Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

**Форма вызова [`apr_xml_parser_done`](../document.lm2#L107354):**

```lm2
document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-471)

Источник: [apr_xml.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L246) · [apr_xml.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_df4075d3db8503a9"></a>
## `apr_xml_parser_feed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@apr_xml_parser` | parser XML для анализа этих данных. |
| `data` | `const_char_ptr` | Данные для анализа. |
| `len` | `apr_size_t` | Длина данных. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )
```

Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова [`apr_xml_parser_feed`](../document.lm2#L107323):**

```lm2
document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-464)

Источник: [apr_xml.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L234) · [apr_xml.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d2bcfb720127f5a8"></a>
## `apr_xml_parser_geterror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@apr_xml_parser` | Анализатор XML для запроса ошибок. |
| `errbuf` | `@char` | buffer для хранения текста ошибки. |
| `errbufsize` | `apr_size_t` | Длина текстового buffer ошибок. |

**Тип результата LMX:** `@char`.

```c
APU_DECLARE ( char * ) apr_xml_parser_geterror ( apr_xml_parser * parser , char * errbuf , apr_size_t errbufsize )
```

Получите дополнительную информацию об ошибке от анализатора.

**Результат:** buffer ошибок

**Форма вызова [`apr_xml_parser_geterror`](../document.lm2#L107339):**

```lm2
document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-487)

Источник: [apr_xml.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L257) · [apr_xml.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c30dc69229a2cc40"></a>
## `apr_xml_quote_elem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `@apr_xml_elem` | Элемент для цитирования |

```c
APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )
```

Цитировать элемент XML

**Нативный результат:** `void`.

**Форма вызова [`apr_xml_quote_elem`](../document.lm2#L107248):**

```lm2
document\xml\apr_util\xml_quote_elem(input_p input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-925)

Источник: [apr_xml.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L320) · [apr_xml.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_029c5d43f01e7863"></a>
## `apr_xml_quote_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `s` | `const_char_ptr` | string для цитирования |
| `quotes` | `int` | Если кавычки верны, замените '"' на '\"'. |

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )
```

цитата string XML. Замените '\<', '\>', and '\&' на '\<', '\>',  и '\&'.

**Результат:** string в кавычках

Примечание. Если string не содержит специальных символов, она не дублируется в пул и возвращается исходная string.

**Форма вызова [`apr_xml_quote_string`](../document.lm2#L107206):**

```lm2
document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-606)

Источник: [apr_xml.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L307) · [apr_xml.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c835d7d0cd1f2cf"></a>
## `apr_xml_to_text`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `@const_apr_xml_elem` | Элемент XML для преобразования |
| `style` | `int` | Как замаскировать XML.  Один из:  APR_XML_X2T_FULL начальный тег, содержимое, конечный тег APR_XML_X2T_INNER только содержимое APR_XML_X2T_LANG_INNER xml:lang + внутреннее содержимое APR_XML_X2T_FULL_NS_LANG        FULL + ns defns + xml:lang APR_XML_X2T_PARSED исходные префиксы |
| `namespaces` | `@apr_array_header_t` | namespace текущего элемента XML. |
| `ns_map` | `@int` | Сопоставление namespace |
| `pbuf` | `const_char_ptr_ptr` | buffer для помещения преобразованного текста в |
| `psize` | `@apr_size_t` | Размер преобразованного текста |

```c
APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )
```

Преобразует дерево элементов XML в плоский текст.

**Нативный результат:** `void`.

**Форма вызова [`apr_xml_to_text`](../document.lm2#L107286):**

```lm2
document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apr_xml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-959)

Источник: [apr_xml.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L269) · [apr_xml.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e32c57226c3109ba"></a>
## `apu_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pvsn` | `@apr_version_t` | pointer на structure версии для возврата информации о версии. |

```c
APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )
```

Возвращает информацию о версии APR-util в числовой форме.

**Нативный результат:** `void`.

**Форма вызова [`apu_version`](../os.lm2#L1985):**

```lm2
os\apr_util\apu_version(input_pvsn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [apu_version.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-22)

Источник: [apu_version.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L121) · [apu_version.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ba740464e3b6fd1d"></a>
## `apu_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apu_version_string ( void )
```

Верните информацию о версии APU в виде string.

**Нативный результат:** `const char *`.

**Форма вызова [`apu_version_string`](../os.lm2#L1961):**

```lm2
os\apr_util\apu_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [apu_version.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-34)

Источник: [apu_version.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L129) · [apu_version.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
