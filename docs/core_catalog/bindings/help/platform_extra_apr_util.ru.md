# platform_extra:apr_util — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0; включённые уведомления разрешительных лицензий сохранены.

<a id="example"></a>
## Пример на LMX · `apr_base64_encode_len`

Для трёх байтов входа рассчитаем размер строки Base64 вместе с завершающим нулём.

```lm2
Base64Capacity:
    return: int
    run:
        int: sourceBytes := 3
        return: document\binary\apr_util\base64_encode_len(sourceBytes)
```

Три исходных байта превращаются в четыре символа. С учётом нуля для результата нужно выделить 5 байтов.

[`apr_base64_encode_len`](#method-capi_4995926417c4fdcd)

## Практические примеры

- [Собрать публичный URL из разобранных частей](#scenario-more_systems_apu_uri_components)

## Примеры вызовов

[`apr_brigade_length`](#worked-capi_94d289b68256a79d) · [`apr_bucket_eos_make`](#worked-capi_e6f00a40ef700cb3) · [`apr_crypto_cleanup`](#worked-capi_d6bb21ee3e862880) · [`apr_crypto_init`](#worked-capi_9fc638f157ca79a3)

[`apr_dbd_transaction_mode_get`](#worked-capi_0de1514c4ba9fff3) · [`apr_dbm_delete`](#worked-capi_24b7bb54c796a78b) · [`apr_ldap_is_ldap_url`](#worked-capi_efbec99ade192405) · [`apr_md4_init`](#worked-capi_c98dc22cfc652bad)

[`apr_memcache_find_server_hash`](#worked-capi_2b6d3fc64f9f5bce) · [`apr_memcache_hash`](#worked-capi_8c3eacb21d55add6) · [`apr_queue_size`](#worked-capi_abec617f584ee888) · [`apr_redis_find_server_hash`](#worked-capi_0ea96f1bf90f2e84)

[`apr_rmm_addr_get`](#worked-capi_1c80865e12352976) · [`apr_rmm_destroy`](#worked-capi_4eee75ff7cdc2c0b) · [`apr_strmatch`](#worked-capi_43bcca599d1a80e1) · [`apr_strmatch_precompile`](#worked-capi_3e7359a2f60634b1)

[`apr_thread_pool_busy_count`](#worked-capi_204596c318ad5316) · [`apr_uri_port_of_scheme`](#worked-capi_83d297b6a90ebddd) · [`ldap_get_option`](#worked-capi_4aaa1548f62a4f22) · [`ldap_info`](#worked-capi_4b413b6d75915493)

[`ldap_init`](#worked-capi_48c47bb17372a2ab) · [`ldap_rebind_init`](#worked-capi_4d00e96a31030c5e) · [`ldap_set_option`](#worked-capi_2d6016c025484b8a) · [`ldap_ssl_deinit`](#worked-capi_91fcfa5753909a00)

[`ldap_ssl_init`](#worked-capi_7a3cacdf1c29c9b0)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a9549b41b334e9a4"></a>
## `apr_base64_decode`

Декодировать string в обычный текст

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_dst` | `@char` | string назначения для обычного текста |
| `coded_src` | `const: @char` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )
```

**Результат:** длина простой текстовой string

**Форма вызова [`apr_base64_decode`](../document.lm2#L583):**

```lm2
document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
```

**Реализация C:** [apr_base64.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-145)

Источник: [apr_base64.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-574) · [apr_base64.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-574)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_998d539a33ca6761"></a>
## `apr_base64_decode_binary`

Декодируйте string EBCDIC в обычный текст.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plain_dst` | `@uchar` | string назначения для обычного текста |
| `coded_src` | `const: @char` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )
```

**Результат:** длина простой текстовой string

**Форма вызова [`apr_base64_decode_binary`](../document.lm2#L629):**

```lm2
document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
```

**Реализация C:** [apr_base64.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-165)

Источник: [apr_base64.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-620) · [apr_base64.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-620)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_00006c3595fd9839"></a>
## `apr_base64_decode_len`

Определите максимальную длину buffer, необходимую для декодирования простой текстовой string с учетом закодированной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_src` | `const: @char` | Закодированная string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )
```

**Результат:** максимальная требуемая длина buffer для простой текстовой string

**Форма вызова [`apr_base64_decode_len`](../document.lm2#L557):**

```lm2
document\binary\apr_util\base64_decode_len(input_coded_src)
```

**Реализация C:** [apr_base64.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-132)

Источник: [apr_base64.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-550) · [apr_base64.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-550)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_becddb92e2c387dc"></a>
## `apr_base64_encode`

Закодируйте текстовую string, используя кодировку base64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_dst` | `@char` | string назначения для закодированной string. |
| `plain_src` | `const: @char` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )
```

**Результат:** длина закодированной string

**Форма вызова [`apr_base64_encode`](../document.lm2#L599):**

```lm2
document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
```

**Реализация C:** [apr_base64.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-216)

Источник: [apr_base64.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-588) · [apr_base64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-588)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbd6edc84e2fb2f8"></a>
## `apr_base64_encode_binary`

Закодируйте string EBCDIC, используя кодировку base64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `coded_dst` | `@char` | string назначения для закодированной string. |
| `plain_src` | `const: @uchar` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )
```

**Результат:** длина закодированной string

**Форма вызова [`apr_base64_encode_binary`](../document.lm2#L615):**

```lm2
document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
```

**Реализация C:** [apr_base64.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-257)

Источник: [apr_base64.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-604) · [apr_base64.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-604)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4995926417c4fdcd"></a>
## `apr_base64_encode_len`

Учитывая длину незакодированной string, получите длину закодированной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `int` | длина незакодированной string. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_len ( int len )
```

**Результат:** длина string после ее кодирования, включая завершающий \0

**Форма вызова [`apr_base64_encode_len`](../document.lm2#L569):**

```lm2
document\binary\apr_util\base64_encode_len(input_len)
```

**Реализация C:** [apr_base64.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-209)

Источник: [apr_base64.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-562) · [apr_base64.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-562)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5046a88d088390b0"></a>
## `apr_bcrypt_encode`

Зашифруйте пароль с помощью алгоритма bcrypt

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pw` | `const: @char` | Текст пароля для формирования парольного хеша bcrypt. † |
| `count` | `uint` | Стоимость кодирования, возможные значения от 4 до 31. |
| `salt` | `const: @uchar` | pointer на двоичные данные, которые будут использоваться в качестве соли для кодирования. |
| `salt_len` | `apr_size_t` | Размер данных соли (должен быть >= 16) |
| `out` | `@char` | string для хранения закодированного пароля. |
| `out_len` | `apr_size_t` | Размер buffer результатов (должен быть >= 61) |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_bcrypt_encode`](../hash.lm2#L144):**

```lm2
hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
```

**Реализация C:** [apr_passwd.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-302)

Источник: [apr_md5.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-142) · [Адаптер LMX: hash.lm2:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-128) · [apr_md5.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-151) · [Адаптер LMX: hash.lm2:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-128)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_189a4962e07b8dbe"></a>
## `apr_brigade_cleanup`

опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Бригада ведер для уборки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_cleanup ( void * data )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_cleanup`](../seq.lm2#L1927):**

```lm2
seq\apr_util\brigade_cleanup(input_data)
```

**Реализация C:** [apr_brigade.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-37)

Источник: [apr_buckets.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-670) · [Адаптер LMX: seq.lm2:1918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1918) · [apr_buckets.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-681) · [Адаптер LMX: seq.lm2:1918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1918)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0617cc82c392d856"></a>
## `apr_brigade_create`

Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для связи с бригадой.  Данные не выделяются из пула, но регистрируется очистка. |
| `list` | `@apr_bucket_alloc_t` | allocator сегментов, который нужно использовать |

**Тип результата LMX:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_create ( apr_pool_t * p , apr_bucket_alloc_t * list )
```

**Результат:** Бригада пустых ведер

**Форма вызова [`apr_brigade_create`](../seq.lm2#L1733):**

```lm2
seq\apr_util\brigade_create(input_p input_list)
```

**Реализация C:** [apr_brigade.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-56)

Источник: [apr_buckets.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-653) · [Адаптер LMX: seq.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1723) · [apr_buckets.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-660) · [Адаптер LMX: seq.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1723)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_447e3fcca0986361"></a>
## `apr_brigade_destroy`

уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер для уничтожения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_destroy ( apr_bucket_brigade * b )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_destroy`](../seq.lm2#L2028):**

```lm2
seq\apr_util\brigade_destroy(input_b)
```

**Реализация C:** [apr_brigade.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-50)

Источник: [apr_buckets.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-663) · [Адаптер LMX: seq.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2021) · [apr_buckets.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-668) · [Адаптер LMX: seq.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2021)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e491dc485252c07"></a>
## `apr_brigade_flatten`

Возьмите бригаду ведра и сохраните данные в плоском char*.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_flatten`](../seq.lm2#L1403):**

```lm2
seq\apr_util\brigade_flatten(input_bb input_c input_len)
```

**Реализация C:** [apr_brigade.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-223)

Источник: [apr_buckets.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-744) · [Адаптер LMX: seq.lm2:1392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1392) · [apr_buckets.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-751) · [Адаптер LMX: seq.lm2:1392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1392)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1bc42ae65b22cf34"></a>
## `apr_brigade_insert_file`

Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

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

**Результат:** последнее ведро вставлено

**Форма вызова [`apr_brigade_insert_file`](../seq.lm2#L1387):**

```lm2
seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
```

**Реализация C:** [apr_brigade.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-717)

Источник: [apr_buckets.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-914) · [Адаптер LMX: seq.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1371) · [apr_buckets.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-926) · [Адаптер LMX: seq.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1371)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_94d289b68256a79d"></a>
## `apr_brigade_length`

Возвращает общую длину бригады.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_length`](../seq.lm2#L1314):**

```lm2
seq\apr_util\brigade_length(input_bb input_read_all input_length)
```

<a id="worked-capi_94d289b68256a79d"></a>
**Пример на LMX · `apr_brigade_length`**

Вызовем `brigade_length` один раз и сравним код с ожидаемым для этого случая.

```lm2
seq\apr_util\apr_status_t: observed := seq\apr_util\brigade_length(bb read_all length)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [apr_brigade.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-190)

Источник: [apr_buckets.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-732) · [Адаптер LMX: seq.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1303) · [apr_buckets.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-740) · [Адаптер LMX: seq.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef131b778bbf9bd"></a>
## `apr_brigade_partition`

Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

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

**Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

**Форма вызова [`apr_brigade_partition`](../seq.lm2#L1298):**

```lm2
seq\apr_util\brigade_partition(input_b input_point input_after_point)
```

**Реализация C:** [apr_brigade.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-104)

Источник: [apr_buckets.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-716) · [Адаптер LMX: seq.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1284) · [apr_buckets.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-728) · [Адаптер LMX: seq.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4017f4a198db6b8e"></a>
## `apr_brigade_pflatten`

Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_pflatten`](../seq.lm2#L1420):**

```lm2
seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
```

**Реализация C:** [apr_brigade.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-270)

Источник: [apr_buckets.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-755) · [Адаптер LMX: seq.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1408) · [apr_buckets.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-762) · [Адаптер LMX: seq.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14bed5b213762021"></a>
## `apr_brigade_printf`

Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `fmt` | `const: @char` | format string для записи |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_printf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , ... ) __attribute__ ( ( format ( printf , 4 , 5 ) ) )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова `apr_brigade_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_brigade.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-639)

Источник: [apr_buckets.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-883) · [Описание LMX: platform_extra_apr_util.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161) · [apr_buckets.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-893) · [Описание LMX: platform_extra_apr_util.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16d79b2ed9bfbb43"></a>
## `apr_brigade_putc`

Эта function записывает символ в бригаду ведер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `c` | `const: char` | Персонаж, которого нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_putc ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char c )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_putc`](../seq.lm2#L1183):**

```lm2
seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
```

**Реализация C:** [apr_brigade.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-432)

Источник: [apr_buckets.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-859) · [Адаптер LMX: seq.lm2:1170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1170) · [apr_buckets.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-867) · [Адаптер LMX: seq.lm2:1170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1170)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29fbe6564f9a7346"></a>
## `apr_brigade_puts`

Эта function записывает string в бригаду ведер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `str` | `const: @char` | string, которую нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_puts ( apr_bucket_brigade * bb , apr_brigade_flush flush , void * ctx , const char * str )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_puts`](../seq.lm2#L1201):**

```lm2
seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
```

**Реализация C:** [apr_brigade.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-619)

Источник: [apr_buckets.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-847) · [Адаптер LMX: seq.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1188) · [apr_buckets.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-855) · [Адаптер LMX: seq.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_930c0b1f076e2e2e"></a>
## `apr_brigade_putstrs`

Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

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

**Результат:** APR_SUCCESS или error code

**Форма вызова `apr_brigade_putstrs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [apr_brigade.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-626)

Источник: [apr_buckets.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-871) · [Описание LMX: platform_extra_apr_util.lmx:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164) · [apr_buckets.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-879) · [Описание LMX: platform_extra_apr_util.lmx:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b96fa0f5966f6f"></a>
## `apr_brigade_split`

Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада раскололась |
| `e` | `@apr_bucket` | Первое ведро, которое нужно переместить |

**Тип результата LMX:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split ( apr_bucket_brigade * b , apr_bucket * e )
```

**Результат:** Новая бригада

**Форма вызова [`apr_brigade_split`](../seq.lm2#L1329):**

```lm2
seq\apr_util\brigade_split(input_b input_e)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: обратите внимание, что эта function всегда выделяет новую бригаду, поэтому следует тщательно учитывать потребление memory.

</details>

**Реализация C:** [apr_brigade.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-98)

Источник: [apr_buckets.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-702) · [Адаптер LMX: seq.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1319) · [apr_buckets.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-713) · [Адаптер LMX: seq.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1319)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_295c5b2a8dee77da"></a>
## `apr_brigade_split_ex`

Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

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

**Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

**Форма вызова [`apr_brigade_split_ex`](../seq.lm2#L1366):**

```lm2
seq\apr_util\brigade_split_ex(input_b input_e input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: обратите внимание, что эта function выделяет новую бригаду, если `a` равен NULL, поэтому следует тщательно учитывать потребление memory.

</details>

**Реализация C:** [apr_brigade.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-71)

Источник: [apr_buckets.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-683) · [Адаптер LMX: seq.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1352) · [apr_buckets.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-698) · [Адаптер LMX: seq.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_af1b891db5d65d5e"></a>
## `apr_brigade_split_line`

Разделите бригаду, чтобы она представляла одну линию LF.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_split_line`](../seq.lm2#L1347):**

```lm2
seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
```

**Реализация C:** [apr_brigade.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-306)

Источник: [apr_buckets.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-767) · [Адаптер LMX: seq.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1334) · [apr_buckets.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-775) · [Адаптер LMX: seq.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1334)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3a9458a92a269002"></a>
## `apr_brigade_to_iovec`

Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_brigade_to_iovec`](../seq.lm2#L1437):**

```lm2
seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
```

**Реализация C:** [apr_brigade.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-364)

Источник: [apr_buckets.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-780) · [Адаптер LMX: seq.lm2:1425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1425) · [apr_buckets.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-789) · [Адаптер LMX: seq.lm2:1425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e6e791eab13941b"></a>
## `apr_brigade_vprintf`

Вычислите printf и поместите полученную string в конец бригады сегментов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `fmt` | `const: @char` | format string для записи |
| `va` | `va_list` | argument для заполнения format |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vprintf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , va_list va )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_vprintf`](../seq.lm2#L1241):**

```lm2
seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
```

**Реализация C:** [apr_brigade.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-687)

Источник: [apr_buckets.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-899) · [Адаптер LMX: seq.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1226) · [apr_buckets.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-909) · [Адаптер LMX: seq.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1226)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c258f019b916cec6"></a>
## `apr_brigade_vputstrs`

Эта function записывает список string в бригаду ведер.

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

**Результат:** APR_SUCCESS или error code.

**Форма вызова [`apr_brigade_vputstrs`](../seq.lm2#L1279):**

```lm2
seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
```

**Реализация C:** [apr_brigade.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-399)

Источник: [apr_buckets.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-792) · [Адаптер LMX: seq.lm2:1266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1266) · [apr_buckets.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-800) · [Адаптер LMX: seq.lm2:1266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e51269f3b37d21a"></a>
## `apr_brigade_write`

Эта function записывает string в бригаду ведер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `str` | `const: @char` | string, которую нужно добавить |
| `nbyte` | `apr_size_t` | Количество byte для записи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_write ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * str , apr_size_t nbyte )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_write`](../seq.lm2#L1221):**

```lm2
seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function apr_brigade_write пытается эффективно обрабатывать сегменты heap. Независимо от объема данных, хранящихся в сегменте heap, сегменты heap имеют фиксированный размер, что способствует их повторному использованию.

Если предпринята попытка записать string в бригаду, которая уже заканчивается heap, эта function попытается упаковать string в оставшееся пространство в предыдущей heap, прежде чем выделить новую heap.

Эта function всегда возвращает APR_SUCCESS, если только не передана function сброса, и в этом случае будет возвращено return value function сброса, если оно используется.

</details>

**Реализация C:** [apr_brigade.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-439)

Источник: [apr_buckets.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-805) · [Адаптер LMX: seq.lm2:1206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1206) · [apr_buckets.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-828) · [Адаптер LMX: seq.lm2:1206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1206)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eb1f1773734938e"></a>
## `apr_brigade_writev`

Эта function записывает несколько string в бригаду ведер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket_brigade` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `@` | structure для передачи в function сброса |
| `vec` | `const: @struct_iovec` | Добавляемые string (адрес плюс длина для каждой) |
| `nvec` | `apr_size_t` | Количество записей в iovec |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_writev ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const struct iovec * vec , apr_size_t nvec )
```

**Результат:** APR_SUCCESS или error code

**Форма вызова [`apr_brigade_writev`](../seq.lm2#L1261):**

```lm2
seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
```

**Реализация C:** [apr_brigade.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-498)

Источник: [apr_buckets.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-832) · [Адаптер LMX: seq.lm2:1246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1246) · [apr_buckets.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-841) · [Адаптер LMX: seq.lm2:1246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1246)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa38629d5d1b489"></a>
## `apr_bucket_alloc`

Выделите memory для использования сегментами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `apr_size_t` | Сумма для выделения. |
| `list` | `@apr_bucket_alloc_t` | allocator, из которого выделяется memory. |

**Тип результата LMX:** `@`.

```c
APU_DECLARE_NONSTD ( void * ) apr_bucket_alloc ( apr_size_t size , apr_bucket_alloc_t * list )
```

**Нативный результат:** `void *`.

**Форма вызова [`apr_bucket_alloc`](../seq.lm2#L1033):**

```lm2
seq\apr_util\bucket_alloc(input_size input_list)
```

**Реализация C:** [apr_buckets_alloc.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-156)

Источник: [apr_buckets.h:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-978) · [Адаптер LMX: seq.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1025) · [apr_buckets.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-983) · [Адаптер LMX: seq.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1025)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c12bf88b69b8a5"></a>
## `apr_bucket_alloc_aligned_floor`

Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | allocator, из которого будет выделена memory. |
| `size` | `apr_size_t` | Запрошенный размер. |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE_NONSTD ( apr_size_t ) apr_bucket_alloc_aligned_floor ( apr_bucket_alloc_t * list , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Результат:** Соответствующий размер с выравниванием/настилом.

**Форма вызова [`apr_bucket_alloc_aligned_floor`](../seq.lm2#L1112):**

```lm2
seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
```

**Реализация C:** [apr_buckets_alloc.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-125)

Источник: [apr_buckets.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-966) · [Адаптер LMX: seq.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1102) · [apr_buckets.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-974) · [Адаптер LMX: seq.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1102)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_495c547084212257"></a>
## `apr_bucket_alloc_create`

Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Базовый apr_allocator_t этого пула используется для выделения memory для allocator сегментов.  Когда пул уничтожается, процедура очистки allocator сегментов освобождает всю выделенную из него memory. |

**Тип результата LMX:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create ( apr_pool_t * p )
```

**Нативный результат:** `apr_bucket_alloc_t *`.

**Форма вызова [`apr_bucket_alloc_create`](../seq.lm2#L2043):**

```lm2
seq\apr_util\bucket_alloc_create(input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

</details>

**Реализация C:** [apr_buckets_alloc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-63)

Источник: [apr_buckets.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-935) · [Адаптер LMX: seq.lm2:2033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2033) · [apr_buckets.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-948) · [Адаптер LMX: seq.lm2:2033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2033)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fcd663738e803ff"></a>
## `apr_bucket_alloc_create_ex`

Создайте allocator сегментов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | Этот apr_allocator_t используется для выделения как allocator сегментов, так и всей memory, выделяемой allocator сегментов.  Вызывающая сторона несет ответственность за уничтожение allocator сегментов и apr_allocator_t — никаких автоматических очисток не произойдет. |

**Тип результата LMX:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create_ex ( apr_allocator_t * allocator )
```

**Нативный результат:** `apr_bucket_alloc_t *`.

**Форма вызова [`apr_bucket_alloc_create_ex`](../seq.lm2#L1965):**

```lm2
seq\apr_util\bucket_alloc_create_ex(input_allocator)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

</details>

**Реализация C:** [apr_buckets_alloc.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-92)

Источник: [apr_buckets.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-950) · [Адаптер LMX: seq.lm2:1957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1957) · [apr_buckets.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-958) · [Адаптер LMX: seq.lm2:1957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1957)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cbe29002b4e8233a"></a>
## `apr_bucket_alloc_destroy`

Уничтожить allocator сегментов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | allocator, который будет уничтожен |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_alloc_destroy ( apr_bucket_alloc_t * list )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_alloc_destroy`](../seq.lm2#L2016):**

```lm2
seq\apr_util\bucket_alloc_destroy(input_list)
```

**Реализация C:** [apr_buckets_alloc.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-112)

Источник: [apr_buckets.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-960) · [Адаптер LMX: seq.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2011) · [apr_buckets.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-964) · [Адаптер LMX: seq.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2011)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_465f71e3af48ea5c"></a>
## `apr_bucket_copy_notimpl`

function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@apr_bucket` | Ведро для копирования |
| `c` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_copy_notimpl ( apr_bucket * e , apr_bucket * * c )
```

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_copy_notimpl`](../seq.lm2#L1662):**

```lm2
seq\apr_util\bucket_copy_notimpl(input_e input_c)
```

**Реализация C:** [apr_buckets.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-37)

Источник: [apr_buckets.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1152) · [Адаптер LMX: seq.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1653) · [apr_buckets.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1159) · [Адаптер LMX: seq.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1653)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c8accfc0286e9c2e"></a>
## `apr_bucket_destroy_noop`

function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Данные ведра для уничтожения |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_destroy_noop ( void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_destroy_noop`](../seq.lm2#L1952):**

```lm2
seq\apr_util\bucket_destroy_noop(input_data)
```

**Реализация C:** [apr_buckets.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-43)

Источник: [apr_buckets.h:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1162) · [Адаптер LMX: seq.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1944) · [apr_buckets.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1171) · [Адаптер LMX: seq.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1944)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b809c9baf30197b2"></a>
## `apr_bucket_eos_create`

Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_create ( apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_eos_create`](../seq.lm2#L1999):**

```lm2
seq\apr_util\bucket_eos_create(input_list)
```

**Реализация C:** [apr_buckets_eos.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-37)

Источник: [apr_buckets.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1337) · [Адаптер LMX: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991) · [apr_buckets.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1343) · [Адаптер LMX: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6f00a40ef700cb3"></a>
## `apr_bucket_eos_make`

Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро EOS. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_make ( apr_bucket * b )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_eos_make`](../seq.lm2#L1978):**

```lm2
seq\apr_util\bucket_eos_make(input_b)
```

<a id="worked-capi_e6f00a40ef700cb3"></a>
**Пример на LMX · `apr_bucket_eos_make`**

Сохраним адрес, возвращённый `bucket_eos_make`, и проверим его перед обращением к данным.

```lm2
@seq\apr_util\apr_bucket: address := seq\apr_util\bucket_eos_make(b)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [apr_buckets_eos.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-27)

Источник: [apr_buckets.h:1345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1345) · [Адаптер LMX: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970) · [apr_buckets.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1352) · [Адаптер LMX: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ef445fe02ca12a5"></a>
## `apr_bucket_file_create`

Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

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

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_file_create`](../seq.lm2#L1686):**

```lm2
seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
```

**Реализация C:** [apr_buckets_file.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-174)

Источник: [apr_buckets.h:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1537) · [Адаптер LMX: seq.lm2:1667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1667) · [apr_buckets.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1553) · [Адаптер LMX: seq.lm2:1667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1667)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_958f6e27605bd115"></a>
## `apr_bucket_file_enable_mmap`

Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро |
| `enabled` | `int` | Следует ли включать отображение memory |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_enable_mmap ( apr_bucket * b , int enabled )
```

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова [`apr_bucket_file_enable_mmap`](../seq.lm2#L1513):**

```lm2
seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
```

**Реализация C:** [apr_buckets_file.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-187)

Источник: [apr_buckets.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1573) · [Адаптер LMX: seq.lm2:1504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1504) · [apr_buckets.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1579) · [Адаптер LMX: seq.lm2:1504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1504)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8857cc632d12dd5e"></a>
## `apr_bucket_file_make`

Сделать ведро, переданное в ведре, ссылкой на файл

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

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_file_make`](../seq.lm2#L1568):**

```lm2
seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
```

**Реализация C:** [apr_buckets_file.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-154)

Источник: [apr_buckets.h:1559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1559) · [Адаптер LMX: seq.lm2:1552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1552) · [apr_buckets.h:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1569) · [Адаптер LMX: seq.lm2:1552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1552)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58719e0168f97e21"></a>
## `apr_bucket_file_set_buf_size`

Установите размер buffer чтения, выделенного корзиной FILE (по умолчанию — `APR_BUCKET_BUFF_SIZE`). Отображение memory отключено.) Актуально/используется только тогда, когда отображение memory отключено (@см. apr_bucket_file_enable_mmap)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро |
| `size` | `apr_size_t` | Размер выделенных buffer |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_set_buf_size ( apr_bucket * b , apr_size_t size )
```

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова [`apr_bucket_file_set_buf_size`](../seq.lm2#L1152):**

```lm2
seq\apr_util\bucket_file_set_buf_size(input_b input_size)
```

**Реализация C:** [apr_buckets_file.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-199)

Источник: [apr_buckets.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1582) · [Адаптер LMX: seq.lm2:1142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1142) · [apr_buckets.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1592) · [Адаптер LMX: seq.lm2:1142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1142)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16b38b973d744f16"></a>
## `apr_bucket_flush_create`

Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_create ( apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_flush_create`](../seq.lm2#L2007):**

```lm2
seq\apr_util\bucket_flush_create(input_list)
```

**Реализация C:** [apr_buckets_flush.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-37)

Источник: [apr_buckets.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1354) · [Адаптер LMX: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991) · [apr_buckets.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1361) · [Адаптер LMX: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c852c4c74faf88dd"></a>
## `apr_bucket_flush_make`

Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро FLUSH. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_make ( apr_bucket * b )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_flush_make`](../seq.lm2#L1986):**

```lm2
seq\apr_util\bucket_flush_make(input_b)
```

**Реализация C:** [apr_buckets_flush.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-27)

Источник: [apr_buckets.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1363) · [Адаптер LMX: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970) · [apr_buckets.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1370) · [Адаптер LMX: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bd5c5da21d4da640"></a>
## `apr_bucket_free`

Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `block` | `@` | Блок memory, который необходимо освободить. |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_free ( void * block )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_bucket_free`](../seq.lm2#L1914):**

```lm2
seq\apr_util\bucket_free(input_block)
```

**Реализация C:** [apr_buckets_alloc.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-221)

Источник: [apr_buckets.h:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-985) · [Адаптер LMX: seq.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1909) · [apr_buckets.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-989) · [Адаптер LMX: seq.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1909)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bb4b1b2cbd3241ef"></a>
## `apr_bucket_heap_create`

Создайте сегмент, ссылаясь на memory в heap. Если вызывающая сторона запрашивает копирование данных, эта function всегда выделяет 4 КБ memory, чтобы в корзину можно было добавить больше данных, не требуя другого выделения. Поэтому не все данные могут быть помещены в корзину. Если копирование не запрошено, сегмент берет на себя ответственность за free()ing memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @char` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `apr_bucket_heap_create_free_func_callback` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_create ( const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_heap_create`](../seq.lm2#L1054):**

```lm2
seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
```

**Реализация C:** [apr_buckets_heap.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-76)

Источник: [apr_buckets.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1416) · [Адаптер LMX: seq.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1038) · [apr_buckets.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1430) · [Адаптер LMX: seq.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1038)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_28aed4ba2b764747"></a>
## `apr_bucket_heap_make`

Сделать корзину, переданную в корзину, ссылкой на данные heap

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро HEAP. |
| `buf` | `const: @char` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `apr_bucket_heap_make_free_func_callback` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_make ( apr_bucket * b , const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_heap_make`](../seq.lm2#L1481):**

```lm2
seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
```

**Реализация C:** [apr_buckets_heap.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=ru#line-43)

Источник: [apr_buckets.h:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1434) · [Адаптер LMX: seq.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1467) · [apr_buckets.h:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1443) · [Адаптер LMX: seq.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1467)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d4bf645cd002b30f"></a>
## `apr_bucket_immortal_create`

Создайте сегмент, относящийся к долгоживущим данным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @char` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_immortal_create`](../seq.lm2#L1070):**

```lm2
seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
```

**Реализация C:** [apr_buckets_simple.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-68)

Источник: [apr_buckets.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1372) · [Адаптер LMX: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059) · [apr_buckets.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1379) · [Адаптер LMX: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4559eed0add1a882"></a>
## `apr_bucket_immortal_make`

Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро IMMORTAL. |
| `buf` | `const: @char` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_immortal_make`](../seq.lm2#L1453):**

```lm2
seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
```

**Реализация C:** [apr_buckets_simple.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-56)

Источник: [apr_buckets.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1383) · [Адаптер LMX: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442) · [apr_buckets.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1390) · [Адаптер LMX: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa53ccef35c61dcb"></a>
## `apr_bucket_mmap_create`

Создайте сегмент, ссылающийся на memory, обработанную mmap().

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

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_mmap_create`](../seq.lm2#L1718):**

```lm2
seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
```

**Реализация C:** [apr_buckets_mmap.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-90)

Источник: [apr_buckets.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1474) · [Адаптер LMX: seq.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1705) · [apr_buckets.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1483) · [Адаптер LMX: seq.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1705)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85dce27e290cab57"></a>
## `apr_bucket_mmap_make`

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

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

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_mmap_make`](../seq.lm2#L1586):**

```lm2
seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
```

**Реализация C:** [apr_buckets_mmap.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-71)

Источник: [apr_buckets.h:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1488) · [Адаптер LMX: seq.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1573) · [apr_buckets.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1497) · [Адаптер LMX: seq.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1573)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c6d57eff7fad9ada"></a>
## `apr_bucket_pipe_create`

Создайте ведро, ссылаясь на трубу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thispipe` | `@apr_file_t` | Труба, которую нужно положить в ведро |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_create ( apr_file_t * thispipe , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pipe_create`](../seq.lm2#L1700):**

```lm2
seq\apr_util\bucket_pipe_create(input_thispipe input_list)
```

**Реализация C:** [apr_buckets_pipe.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-101)

Источник: [apr_buckets.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1519) · [Адаптер LMX: seq.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1691) · [apr_buckets.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1525) · [Адаптер LMX: seq.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1691)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8f805a9c42a84db8"></a>
## `apr_bucket_pipe_make`

Сделать ведро, переданное в ведре, ссылкой на трубу

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро PIPE. |
| `thispipe` | `@apr_file_t` | Труба, которую нужно положить в ведро |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_make ( apr_bucket * b , apr_file_t * thispipe )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pipe_make`](../seq.lm2#L1547):**

```lm2
seq\apr_util\bucket_pipe_make(input_b input_thispipe)
```

**Реализация C:** [apr_buckets_pipe.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-78)

Источник: [apr_buckets.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1528) · [Адаптер LMX: seq.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1538) · [apr_buckets.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1534) · [Адаптер LMX: seq.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5238a5162854a807"></a>
## `apr_bucket_pool_create`

Создайте сегмент, ссылающийся на memory, выделенную из пула.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @char` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `@apr_pool_t` | Пул, из которого была выделена memory |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_create ( const char * buf , apr_size_t length , apr_pool_t * pool , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pool_create`](../seq.lm2#L1097):**

```lm2
seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
```

**Реализация C:** [apr_buckets_pool.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-122)

Источник: [apr_buckets.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1447) · [Адаптер LMX: seq.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1084) · [apr_buckets.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1456) · [Адаптер LMX: seq.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1084)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5d399f3896f3f0c7"></a>
## `apr_bucket_pool_make`

Сделайте так, чтобы сегмент, переданный в сегменте, ссылался на данные пула

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое можно превратить в ведро для бассейна |
| `buf` | `const: @char` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `@apr_pool_t` | Пул, из которого была выделена memory |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_make ( apr_bucket * b , const char * buf , apr_size_t length , apr_pool_t * pool )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_pool_make`](../seq.lm2#L1499):**

```lm2
seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
```

**Реализация C:** [apr_buckets_pool.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=ru#line-93)

Источник: [apr_buckets.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1461) · [Адаптер LMX: seq.lm2:1486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1486) · [apr_buckets.h:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1469) · [Адаптер LMX: seq.lm2:1486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3ee05dd7b792069"></a>
## `apr_bucket_setaside_noop`

Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно отложить |
| `pool` | `@apr_pool_t` | Пул, определяющий желаемое lifetime данных сегмента. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_noop ( apr_bucket * data , apr_pool_t * pool )
```

**Результат:** APR_SUCCESS

**Форма вызова [`apr_bucket_setaside_noop`](../seq.lm2#L1602):**

```lm2
seq\apr_util\bucket_setaside_noop(input_data input_pool)
```

**Реализация C:** [apr_buckets.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-19)

Источник: [apr_buckets.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1120) · [Адаптер LMX: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591) · [apr_buckets.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1129) · [Адаптер LMX: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ce9b04c2a1a50a02"></a>
## `apr_bucket_setaside_notimpl`

function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно отложить |
| `pool` | `@apr_pool_t` | Пул, определяющий желаемое lifetime данных сегмента. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_notimpl ( apr_bucket * data , apr_pool_t * pool )
```

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_setaside_notimpl`](../seq.lm2#L1610):**

```lm2
seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
```

**Реализация C:** [apr_buckets.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-25)

Источник: [apr_buckets.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1132) · [Адаптер LMX: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591) · [apr_buckets.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1139) · [Адаптер LMX: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5faa19b502e2fb9e"></a>
## `apr_bucket_shared_copy`

Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_bucket` | Ведро для копирования |
| `b` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_copy ( apr_bucket * a , apr_bucket * * b )
```

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_shared_copy`](../seq.lm2#L1639):**

```lm2
seq\apr_util\bucket_shared_copy(input_a input_b)
```

**Реализация C:** [apr_buckets_refcount.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-33)

Источник: [apr_buckets.h:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1312) · [Адаптер LMX: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629) · [apr_buckets.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1321) · [Адаптер LMX: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a5966b2f9444a8d4"></a>
## `apr_bucket_shared_destroy`

Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | pointer личных данных из корзины, которую нужно уничтожить. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_bucket_shared_destroy ( void * data )
```

**Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

**Форма вызова [`apr_bucket_shared_destroy`](../seq.lm2#L1940):**

```lm2
seq\apr_util\bucket_shared_destroy(input_data)
```

**Реализация C:** [apr_buckets_refcount.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-44)

Источник: [apr_buckets.h:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1288) · [Адаптер LMX: seq.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1931) · [apr_buckets.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1296) · [Адаптер LMX: seq.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1931)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c55598af80105969"></a>
## `apr_bucket_shared_make`

Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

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

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_shared_make`](../seq.lm2#L1533):**

```lm2
seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
```

**Реализация C:** [apr_buckets_refcount.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-51)

Источник: [apr_buckets.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1270) · [Адаптер LMX: seq.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1518) · [apr_buckets.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1284) · [Адаптер LMX: seq.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e939898eca2903cd"></a>
## `apr_bucket_shared_split`

Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_split ( apr_bucket * b , apr_size_t point )
```

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_shared_split`](../seq.lm2#L1128):**

```lm2
seq\apr_util\bucket_shared_split(input_b input_point)
```

**Реализация C:** [apr_buckets_refcount.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-19)

Источник: [apr_buckets.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1298) · [Адаптер LMX: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117) · [apr_buckets.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1309) · [Адаптер LMX: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa64cb98902e85f4"></a>
## `apr_bucket_simple_copy`

Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_bucket` | Ведро для копирования |
| `b` | `@@apr_bucket` | Возвращает pointer на новый сегмент |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_copy ( apr_bucket * a , apr_bucket * * b )
```

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_simple_copy`](../seq.lm2#L1649):**

```lm2
seq\apr_util\bucket_simple_copy(input_a input_b)
```

**Реализация C:** [apr_buckets_simple.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-19)

Источник: [apr_buckets.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1254) · [Адаптер LMX: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629) · [apr_buckets.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1264) · [Адаптер LMX: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1f341daac9b324bb"></a>
## `apr_bucket_simple_split`

Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_split ( apr_bucket * b , apr_size_t point )
```

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова [`apr_bucket_simple_split`](../seq.lm2#L1138):**

```lm2
seq\apr_util\bucket_simple_split(input_b input_point)
```

**Реализация C:** [apr_buckets_simple.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-28)

Источник: [apr_buckets.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1240) · [Адаптер LMX: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117) · [apr_buckets.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1251) · [Адаптер LMX: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d1cf72281c1fbb59"></a>
## `apr_bucket_socket_create`

Создайте корзину, ссылаясь на socket.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thissock` | `@apr_socket_t` | Розетка для установки в ведро |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_create ( apr_socket_t * thissock , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_socket_create`](../seq.lm2#L1857):**

```lm2
seq\apr_util\bucket_socket_create(input_thissock input_list)
```

**Реализация C:** [apr_buckets_socket.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-96)

Источник: [apr_buckets.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1502) · [Адаптер LMX: seq.lm2:1848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1848) · [apr_buckets.h:1508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1508) · [Адаптер LMX: seq.lm2:1848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1848)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d462d986c1b01e75"></a>
## `apr_bucket_socket_make`

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро SOCKET. |
| `thissock` | `@apr_socket_t` | Розетка для установки в ведро |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_make ( apr_bucket * b , apr_socket_t * thissock )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_socket_make`](../seq.lm2#L1624):**

```lm2
seq\apr_util\bucket_socket_make(input_b input_thissock)
```

**Реализация C:** [apr_buckets_socket.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-78)

Источник: [apr_buckets.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1510) · [Адаптер LMX: seq.lm2:1615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1615) · [apr_buckets.h:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1516) · [Адаптер LMX: seq.lm2:1615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1615)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_817c715a5d5d94b8"></a>
## `apr_bucket_split_notimpl`

function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@apr_bucket` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | Место для разделения ведра |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_split_notimpl ( apr_bucket * data , apr_size_t point )
```

**Результат:** APR_ENOTIMPL

**Форма вызова [`apr_bucket_split_notimpl`](../seq.lm2#L1165):**

```lm2
seq\apr_util\bucket_split_notimpl(input_data input_point)
```

**Реализация C:** [apr_buckets.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-31)

Источник: [apr_buckets.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1142) · [Адаптер LMX: seq.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1156) · [apr_buckets.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1149) · [Адаптер LMX: seq.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_335ccf2dc8107726"></a>
## `apr_bucket_transient_create`

Создайте сегмент, ссылаясь на данные в stack.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @char` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `@apr_bucket_alloc_t` | Список свободных мест, из которого следует выделить этот сегмент |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_transient_create`](../seq.lm2#L1079):**

```lm2
seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
```

**Реализация C:** [apr_buckets_simple.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-109)

Источник: [apr_buckets.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1394) · [Адаптер LMX: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059) · [apr_buckets.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1401) · [Адаптер LMX: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_69ec586bff4816db"></a>
## `apr_bucket_transient_make`

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `@apr_bucket` | Из ковша сделать ведро TRANSIENT. |
| `buf` | `const: @char` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

**Тип результата LMX:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова [`apr_bucket_transient_make`](../seq.lm2#L1462):**

```lm2
seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
```

**Реализация C:** [apr_buckets_simple.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-98)

Источник: [apr_buckets.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1405) · [Адаптер LMX: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442) · [apr_buckets.h:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1412) · [Адаптер LMX: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc907dbef6cca061"></a>
## `apr_crypto_block_cleanup`

Очистите context шифрования/дешифрования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )
```

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

**Форма вызова [`apr_crypto_block_cleanup`](../crypto.lm2#L435):**

```lm2
crypto\apr_util\crypto_block_cleanup(input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. После очистки context можно использовать повторно, если это необходимо.

</details>

**Реализация C:** [apr_crypto.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-635)

Источник: [apr_crypto.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-475) · [Адаптер LMX: crypto.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-428) · [apr_crypto.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-481) · [Адаптер LMX: crypto.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_569a026a2aa8cecc"></a>
## `apr_crypto_block_decrypt`

Расшифруйте данные, предоставленные входом, и запишите их на выход.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `in` | `const: @uchar` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_decrypt`](../crypto.lm2#L383):**

```lm2
crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_decrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

</details>

**Реализация C:** [apr_crypto.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-598)

Источник: [apr_crypto.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-432) · [Адаптер LMX: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-368) · [apr_crypto.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-450) · [Адаптер LMX: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_468ea2c610d6aff7"></a>
## `apr_crypto_block_decrypt_finish`

Расшифруйте окончательный блок данных, запишите его.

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

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_decrypt_finish`](../crypto.lm2#L412):**

```lm2
crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_decrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_decrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_decrypt_init().

</details>

**Реализация C:** [apr_crypto.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-623)

Источник: [apr_crypto.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-454) · [Адаптер LMX: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-399) · [apr_crypto.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-472) · [Адаптер LMX: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35829cc15b231c92"></a>
## `apr_crypto_block_decrypt_init`

Инициализируйте context для расшифровки произвольных данных с использованием заданного ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | Возвращен context блока, см. примечание. |
| `blockSize` | `@apr_size_t` | Размер блока шифра. |
| `iv` | `const: @uchar` | Необязательный вектор инициализации. |
| `key` | `const: @apr_crypto_key_t` | Ключевая structure для использования. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )
```

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_decrypt_init`](../crypto.lm2#L214):**

```lm2
crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

</details>

**Реализация C:** [apr_crypto.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-573)

Источник: [apr_crypto.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-415) · [Адаптер LMX: crypto.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-198) · [apr_crypto.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-428) · [Адаптер LMX: crypto.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_241950f06d7beae7"></a>
## `apr_crypto_block_encrypt`

Зашифруйте данные, предоставленные на входе, и запишите их на выход.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@@uchar` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `@apr_size_t` | Здесь будет записана длина вывода. |
| `in` | `const: @uchar` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `@apr_crypto_block_t` | Используемый context блока. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_encrypt`](../crypto.lm2#L394):**

```lm2
crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_encrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

</details>

**Реализация C:** [apr_crypto.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-529)

Источник: [apr_crypto.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-372) · [Адаптер LMX: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-368) · [apr_crypto.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-390) · [Адаптер LMX: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_57b358449166ca40"></a>
## `apr_crypto_block_encrypt_finish`

Зашифровать окончательный блок данных и записать его.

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

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_encrypt_finish`](../crypto.lm2#L423):**

```lm2
crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_encrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_encrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_encrypt_init().

</details>

**Реализация C:** [apr_crypto.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-554)

Источник: [apr_crypto.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-394) · [Адаптер LMX: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-399) · [apr_crypto.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-412) · [Адаптер LMX: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3786d98a675ecaa6"></a>
## `apr_crypto_block_encrypt_init`

Инициализируйте context для шифрования произвольных данных с использованием заданного ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | Возвращен context блока, см. примечание. |
| `iv` | `const: @@uchar` | Необязательный вектор инициализации. Если указан buffer NULL, IV будет создан случайным образом в пространстве, выделенном из пула. Если указанный buffer не NULL, будет использоваться IV в buffer. |
| `key` | `const: @apr_crypto_key_t` | Ключевая structure для использования. |
| `blockSize` | `@apr_size_t` | Размер блока шифра. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )
```

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_block_encrypt_init`](../crypto.lm2#L193):**

```lm2
crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

</details>

**Реализация C:** [apr_crypto.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-504)

Источник: [apr_crypto.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-352) · [Адаптер LMX: crypto.lm2:175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-175) · [apr_crypto.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-368) · [Адаптер LMX: crypto.lm2:175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d6bb21ee3e862880"></a>
## `apr_crypto_cleanup`

Очистите context шифрования/дешифрования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@apr_crypto_t` | context, который нужно использовать. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )
```

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

**Форма вызова [`apr_crypto_cleanup`](../crypto.lm2#L447):**

```lm2
crypto\apr_util\crypto_cleanup(input_f)
```

<a id="worked-capi_d6bb21ee3e862880"></a>
**Пример на LMX · `apr_crypto_cleanup`**

Вызовем `crypto_cleanup` один раз и сравним код с ожидаемым для этого случая.

```lm2
crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_cleanup(f)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. После очистки context можно использовать повторно, если это необходимо.

</details>

**Реализация C:** [apr_crypto.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-646)

Источник: [apr_crypto.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-483) · [Адаптер LMX: crypto.lm2:440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-440) · [apr_crypto.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-489) · [Адаптер LMX: crypto.lm2:440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_db9a131f5676ec67"></a>
## `apr_crypto_clear`

Обнуление buffer, предоставляемого при очистке пула.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_crypto_clear`](../crypto.lm2#L170):**

```lm2
crypto\apr_util\crypto_clear(input_pool input_buffer input_size)
```

**Реализация C:** [apr_crypto.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-131)

Источник: [apr_crypto.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-180) · [Адаптер LMX: crypto.lm2:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-160) · [apr_crypto.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-187) · [Адаптер LMX: crypto.lm2:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a58740df68124be2"></a>
## `apr_crypto_driver_name`

Вернуть имя водителя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_crypto_driver_t` | - Используемый драйвер. |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )
```

**Результат:** Имя водителя.

**Форма вызова [`apr_crypto_driver_name`](../crypto.lm2#L482):**

```lm2
crypto\apr_util\crypto_driver_name(input_driver)
```

**Реализация C:** [apr_crypto.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-353)

Источник: [apr_crypto.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-475) · [apr_crypto.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-475)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d550a1a2d4518eb2"></a>
## `apr_crypto_equals`

Тайминг атакует безопасное сравнение buffer, где время выполнения зависит не от сравниваемых byte, а исключительно от количества byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf1` | `const: @` | - первый buffer для сравнения |
| `buf2` | `const: @` | - второй buffer для сравнения |
| `size` | `apr_size_t` | - размер buffer для сравнения |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )
```

**Результат:** 1, если buffer равны, 0 в противном случае.

**Форма вызова [`apr_crypto_equals`](../crypto.lm2#L142):**

```lm2
crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
```

**Реализация C:** [apr_crypto.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-219)

Источник: [apr_crypto.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-130) · [apr_crypto.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-208) · [Адаптер LMX: crypto.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bc1bd54834744ca8"></a>
## `apr_crypto_error`

Получите результат последней операции над context. Если результат NULL, операция прошла успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `const: @@apu_err_t` | - structure результата |
| `f` | `const: @apr_crypto_t` | - pointer context |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )
```

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_error`](../crypto.lm2#L363):**

```lm2
crypto\apr_util\crypto_error(input_result input_f)
```

**Реализация C:** [apr_crypto.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-366)

Источник: [apr_crypto.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-243) · [Адаптер LMX: crypto.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-354) · [apr_crypto.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-250) · [Адаптер LMX: crypto.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-354)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1287284031c59b07"></a>
## `apr_crypto_get_block_key_modes`

Получите hash table ключевых режимов, связанную с именем режима и pointer на apr_crypto_block_key_mode_t, который, в свою очередь, начинается с integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `modes` | `@@apr_hash_t` | - хеш-таблица ключевых режимов, привязанных к константам. |
| `f` | `const: @apr_crypto_t` | - context шифрования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )
```

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_get_block_key_modes`](../crypto.lm2#L314):**

```lm2
crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
```

**Реализация C:** [apr_crypto.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-421)

Источник: [apr_crypto.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-285) · [Адаптер LMX: crypto.lm2:304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-304) · [apr_crypto.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-294) · [Адаптер LMX: crypto.lm2:304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-304)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34fe1c2bd4bccf18"></a>
## `apr_crypto_get_block_key_types`

Получите hash table type ключей, основанную на имени type и pointer на apr_crypto_block_key_type_t, который, в свою очередь, начинается с integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `types` | `@@apr_hash_t` | - хэш-таблица type ключей, привязанных к константам. |
| `f` | `const: @apr_crypto_t` | - context шифрования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )
```

**Результат:** APR_SUCCESS для успеха

**Форма вызова [`apr_crypto_get_block_key_types`](../crypto.lm2#L328):**

```lm2
crypto\apr_util\crypto_get_block_key_types(input_types input_f)
```

**Реализация C:** [apr_crypto.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-406)

Источник: [apr_crypto.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-273) · [Адаптер LMX: crypto.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-318) · [apr_crypto.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-282) · [Адаптер LMX: crypto.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-318)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f6df5af38a9d3e8"></a>
## `apr_crypto_get_driver`

Получить структуру драйвера для имени

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @@apr_crypto_driver_t` | - pointer на структуру драйвера. |
| `name` | `const: @char` | - имя водителя |
| `params` | `const: @char` | - array parameter инициализации |
| `result` | `const: @@apu_err_t` | - результат и сообщение об ошибке при сбое |
| `pool` | `@apr_pool_t` | - (процессный) пул для регистрации очистки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )
```

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова [`apr_crypto_get_driver`](../crypto.lm2#L349):**

```lm2
crypto\apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NSS: параметры могут иметь ключи "dir", "key3", "cert7"  и "secmod", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом или табуляцией. Если значение содержит пробел, заключите всю пару значений ключа в кавычки: "dir=My Directory".
OpenSSL: в настоящее время параметры не поддерживаются.

</details>

**Реализация C:** [apr_crypto.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-241)

Источник: [apr_crypto.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-333) · [apr_crypto.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-229) · [Адаптер LMX: crypto.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9fc638f157ca79a3"></a>
## `apr_crypto_init`

Выполните однократную инициализацию. Звоните только один раз.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - пул для регистрации любых очисток при завершении работы и т. д. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )
```

**Результат:** APR_NOTIMPL в случае отсутствия поддержки шифрования.

**Форма вызова [`apr_crypto_init`](../crypto.lm2#L459):**

```lm2
crypto\apr_util\crypto_init(input_pool)
```

<a id="worked-capi_9fc638f157ca79a3"></a>
**Пример на LMX · `apr_crypto_init`**

Вызовем `crypto_init` один раз и сравним код с ожидаемым для этого случая.

```lm2
crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_init(pool)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [apr_crypto.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-94)

Источник: [apr_crypto.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-172) · [Адаптер LMX: crypto.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-452) · [apr_crypto.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-178) · [Адаптер LMX: crypto.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-452)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6b57c375184449b"></a>
## `apr_crypto_key`

Создайте ключ на основе предоставленного секретного кода или фразы-пароля. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | Ключ вернулся, см. примечание. |
| `rec` | `const: @apr_crypto_key_rec_t` | Ключевая record, из которой будет получен ключ. |
| `f` | `const: @apr_crypto_t` | context, который нужно использовать. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )
```

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_key`](../crypto.lm2#L277):**

```lm2
crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.

</details>

**Реализация C:** [apr_crypto.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-443)

Источник: [apr_crypto.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-297) · [Адаптер LMX: crypto.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-260) · [apr_crypto.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-313) · [Адаптер LMX: crypto.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-260)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b7d698f2f353e928"></a>
## `apr_crypto_make`

Создайте context для поддержки шифрования. Ключи, сертификаты, алгоритмы и другие parameter будут установлены для каждого context. Одновременно можно создать более одного context. Очистка будет автоматически зарегистрирована в данном пуле, чтобы гарантировать корректное завершение работы. NSS: на данный момент parameter не поддерживаются. OpenSSL: parameter могут иметь ключ "engine", за которым следуют знак равенства и значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@@apr_crypto_t` | - здесь будет записан pointer context |
| `driver` | `const: @apr_crypto_driver_t` | - драйвер для использования |
| `params` | `const: @char` | - array ключевых parameter |
| `pool` | `@apr_pool_t` | - пул процессов |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )
```

**Результат:** APR_EINVAL, если f, driver или pool равен NULL. APR_ENOENGINE, если указанный криптографический механизм не существует. APR_EINITENGINE, если этот механизм невозможно инициализировать.

**Форма вызова [`apr_crypto_make`](../crypto.lm2#L299):**

```lm2
crypto\apr_util\crypto_make(input_f input_driver input_params input_pool)
```

**Реализация C:** [apr_crypto.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-387)

Источник: [apr_crypto.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-253) · [Адаптер LMX: crypto.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-282) · [apr_crypto.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-269) · [Адаптер LMX: crypto.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_23fe10a3d3c364cd"></a>
## `apr_crypto_memzero`

Обнулить переданный buffer так, чтобы compiler не мог удалить это обнуление при оптимизации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | - buffer для обнуления |
| `size` | `apr_size_t` | - размер buffer для обнуления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_crypto_memzero`](../crypto.lm2#L155):**

```lm2
crypto\apr_util\crypto_memzero(input_buffer input_size)
```

**Реализация C:** [apr_crypto.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-155)

Источник: [apr_crypto.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-190) · [Адаптер LMX: crypto.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-147) · [apr_crypto.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_67da53c606587b9c"></a>
## `apr_crypto_passphrase`

Создайте ключ на основе заданной фразы-пароля. По умолчанию для генерации ключа из парольной фразы используется алгоритм PBKDF2. Ожидается, что одна и та же фраза-пароль будет генерировать один и тот же ключ независимо от используемой серверной криптоплатформы. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | Ключ вернулся, см. примечание. |
| `ivSize` | `@apr_size_t` | Размер вектора инициализации будет возвращен в зависимости от того, подходит ли IV для этого type шифрования. |
| `pass` | `const: @char` | Используемая парольная фраза. |
| `passLen` | `apr_size_t` | Длина парольной фразы в byte |
| `salt` | `const: @uchar` | Соль, которую можно использовать. |
| `saltLen` | `apr_size_t` | Длина соли в byte |
| `type` | `const: apr_crypto_block_key_type_e` | 3DES_192, AES_128, AES_192, AES_256. |
| `mode` | `const: apr_crypto_block_key_mode_e` | Электронная кодовая книга/цепочка блоков шифров. |
| `doPad` | `const: int` | Подложите при необходимости. |
| `iterations` | `const: int` | Количество итераций для использования в алгоритме |
| `f` | `const: @apr_crypto_t` | context, который нужно использовать. |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )
```

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

**Форма вызова [`apr_crypto_passphrase`](../crypto.lm2#L255):**

```lm2
crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.
устарел: заменен на apr_crypto_key().

</details>

**Реализация C:** [apr_crypto.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-477)

Источник: [apr_crypto.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-219) · [apr_crypto.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-345) · [Адаптер LMX: crypto.lm2:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c43a0e80529fa71f"></a>
## `apr_crypto_shutdown`

Завершите работу криптобиблиотеки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_crypto_driver_t` | - драйвер для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )
```

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

**Форма вызова [`apr_crypto_shutdown`](../crypto.lm2#L471):**

```lm2
crypto\apr_util\crypto_shutdown(input_driver)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Ожидается, что после завершения работы function инициализации можно будет вызвать снова.

</details>

**Реализация C:** [apr_crypto.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-657)

Источник: [apr_crypto.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-491) · [Адаптер LMX: crypto.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-464) · [apr_crypto.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-497) · [Адаптер LMX: crypto.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c811f3898dfb9c57"></a>
## `apr_date_checkmask`

Сравнение string с mask. mask проверяет точное совпадение любого другого символа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | string для сравнения |
| `mask` | `const: @char` | Символы mask (произвольный максимум — символы 256):  '\@' – заглавная буква '\$' – строчная буква '\&' – шестнадцатеричная цифра '#' – цифра '~' – цифра или пробел '*' – проглотить оставшиеся символы |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )
```

**Результат:** 1, если string совпадает, 0 в противном случае.

**Форма вызова [`apr_date_checkmask`](../os.lm2#L13935):**

```lm2
os\time\apr_util\date_checkmask(input_data input_mask)
```

**Реализация C:** [apr_date.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-55)

Источник: [apr_date.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-45) · [Адаптер LMX: os.lm2:13925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13925) · [apr_date.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:13925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13925)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b368021b454eb48"></a>
## `apr_date_parse_http`

Анализирует дату HTTP в одной из трех стандартных форм:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date` | `const: @char` | Дата в одном из трех format, указанных выше. |

**Тип результата LMX:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )
```

**Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

**Форма вызова [`apr_date_parse_http`](../os.lm2#L13947):**

```lm2
os\time\apr_util\date_parse_http(input_date)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вс, 06 ноя 1994 08:49:37 GMT  ; RFC 822, обновлено RFC 1123
воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
Sun ноя 6 08:49:37 1994       ; ANSI C's asctime() format

</details>

**Реализация C:** [apr_date.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-145)

Источник: [apr_date.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-62) · [Адаптер LMX: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13939) · [apr_date.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bc8f1e28e0ba5d1"></a>
## `apr_date_parse_rfc`

Анализирует string, похожую на RFC 822 date. Это сделано для облегчения анализа дат. Следовательно, это будет анализировать более широкий диапазон дат, чем apr_date_parse_http.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date` | `const: @char` | Дата в одном из format выше |

**Тип результата LMX:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_rfc ( const char * date )
```

**Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

**Форма вызова [`apr_date_parse_rfc`](../os.lm2#L13956):**

```lm2
os\time\apr_util\date_parse_rfc(input_date)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Известная почтовая программа (или плакат, если почтовая программа неизвестна), которую видели в дикой природе, включена в неизвестные format.

Воскресенье, 06 ноябрь 1994 08:49:37 GMT  ; RFC 822, Обновлено RFC 1123
Воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
Sun Nov 6 08:49:37 1994       ; ANSI C format asctime() Sun, 6 ноя 1994 08:49:37 GMT   ; RFC 822, обновлен RFC 1123
Вс, 06 ноя 94 08:49:37 GMT    ; RFC 822
Вс, 6 ноя 94 08:49:37 GMT     ; RFC 822
Вс, 06 ноя 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk] Вс, 6 ноя 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk] Вс, 06 ноя 94 8:49:37 GMT     ; Unknown [Elm 70.85] Вс, 6 ноя 94 8:49:37 GMT      ; Неизвестно [Вяз 70.85]

</details>

**Реализация C:** [apr_date.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=ru#line-319)

Источник: [apr_date.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13939) · [apr_date.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=ru#line-99) · [Адаптер LMX: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ec09b7891bd18b77"></a>
## `apr_dbd_check_conn`

check_conn: проверить состояние подключения к базе данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - соединение для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )
```

**Результат:** APR_SUCCESS или ошибка

**Форма вызова [`apr_dbd_check_conn`](../db.lm2#L21348):**

```lm2
db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
```

**Реализация C:** [apr_dbd.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-293)

Источник: [apr_dbd.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:21337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21337) · [apr_dbd.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-193) · [Адаптер LMX: db.lm2:21337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21337)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a0419a6ef21d4ade"></a>
## `apr_dbd_close`

apr_dbd_close: закрыть соединение с серверной частью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - структура драйвера. |
| `handle` | `@apr_dbd_t` | - ручка для закрытия |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

**Результат:** APR_SUCCESS для статуса успеха или ошибки.

**Форма вызова [`apr_dbd_close`](../db.lm2#L21178):**

```lm2
db\sql\apr_util\dbd_close(input_driver input_handle)
```

**Реализация C:** [apr_dbd.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-276)

Источник: [apr_dbd.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:21169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21169) · [apr_dbd.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-165) · [Адаптер LMX: db.lm2:21169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cd8bef857be86de5"></a>
## `apr_dbd_datum_get`

apr_dbd_datum_get: получить двоичную запись из строки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `row` | `@apr_dbd_row_t` | - pointer строки |
| `col` | `int` | - номер записи |
| `type` | `apr_dbd_type_e` | - type данных, которые нужно получить |
| `data` | `@` | - pointer на данные, выделенные вызывающим объектом |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )
```

**Результат:** APR_SUCCESS в случае успеха, APR_ENOENT, если данные NULL или APR_EGENERAL.

**Форма вызова [`apr_dbd_datum_get`](../db.lm2#L21164):**

```lm2
db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
```

**Реализация C:** [apr_dbd.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-568)

Источник: [apr_dbd.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-530) · [Адаптер LMX: db.lm2:21149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21149) · [apr_dbd.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-539) · [Адаптер LMX: db.lm2:21149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3deef951a4aaabff"></a>
## `apr_dbd_error`

apr_dbd_error: получить текущее сообщение об ошибке (если есть)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - связь |
| `errnum` | `int` | - error code из операции, которая вернула ошибку |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )
```

**Результат:** текущее сообщение об ошибке базы данных или сообщение об errnum (зависит от реализации, игнорируется ли errnum)

**Форма вызова [`apr_dbd_error`](../db.lm2#L21208):**

```lm2
db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
```

**Реализация C:** [apr_dbd.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-354)

Источник: [apr_dbd.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-344) · [Адаптер LMX: db.lm2:21196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21196) · [apr_dbd.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:21196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_accc3489094b6d87"></a>
## `apr_dbd_escape`

apr_dbd_escape: экранируйте string, чтобы ее можно было безопасно использовать в запросе/выборе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения результата |
| `string` | `const: @char` | - string для выхода |
| `handle` | `@apr_dbd_t` | - связь |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )
```

**Результат:** сбежавшая, безопасная string

**Форма вызова [`apr_dbd_escape`](../db.lm2#L21274):**

```lm2
db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
```

**Реализация C:** [apr_dbd.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-360)

Источник: [apr_dbd.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:21261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21261) · [apr_dbd.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-363) · [Адаптер LMX: db.lm2:21261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21261)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7b3340a9777762f7"></a>
## `apr_dbd_get_driver`

apr_dbd_get_driver: получить структуру драйвера для имени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - (процессный) пул для регистрации очистки |
| `name` | `const: @char` | - имя водителя |
| `driver` | `const: @@apr_dbd_driver_t` | - pointer на структуру драйвера. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )
```

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова [`apr_dbd_get_driver`](../db.lm2#L21090):**

```lm2
db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
```

**Реализация C:** [apr_dbd.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-155)

Источник: [apr_dbd.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:21078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21078) · [apr_dbd.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:21078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21078)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a02ce0175e4c020"></a>
## `apr_dbd_get_entry`

apr_dbd_get_entry: получить запись из строки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `row` | `@apr_dbd_row_t` | - pointer строки |
| `col` | `int` | - номер записи |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )
```

**Результат:** значение из строки или NULL, если столбец выходит за пределы.

**Форма вызова [`apr_dbd_get_entry`](../db.lm2#L21144):**

```lm2
db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
```

**Реализация C:** [apr_dbd.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-342)

Источник: [apr_dbd.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:21133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21133) · [apr_dbd.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:21133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_68a6a19f0d5a349b"></a>
## `apr_dbd_get_name`

apr_dbd_get_name: получить имя записи из набора результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - pointer набора результатов |
| `col` | `int` | - номер записи |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )
```

**Результат:** имя записи или NULL, если столбец выходит за пределы.

**Форма вызова [`apr_dbd_get_name`](../db.lm2#L21128):**

```lm2
db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
```

**Реализация C:** [apr_dbd.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-348)

Источник: [apr_dbd.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:21117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21117) · [apr_dbd.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:21117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f118a40cefee3cf"></a>
## `apr_dbd_get_row`

apr_dbd_get_row: получить строку из набора результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для выделения строки |
| `res` | `@apr_dbd_results_t` | - pointer набора результатов |
| `row` | `@@apr_dbd_row_t` | - pointer на pointer строки.  При входе может указывать на NULL. |
| `rownum` | `int` | - номер строки (считая от 1), либо -1 для "next row". Игнорируется, если произвольный доступ не поддерживается. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )
```

**Результат:** 0 — успех, -1 — число строк выходит за пределы допустимого диапазона или данные завершены.

**Форма вызова [`apr_dbd_get_row`](../db.lm2#L21332):**

```lm2
db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
```

**Реализация C:** [apr_dbd.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-334)

Источник: [apr_dbd.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:21317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21317) · [apr_dbd.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-319) · [Адаптер LMX: db.lm2:21317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b5a20d7783e3a70d"></a>
## `apr_dbd_init`

apr_dbd_init: выполнить однократную инициализацию. Звоните только один раз.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | - пул для регистрации любых очисток при завершении работы и т. д. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbd_init`](../db.lm2#L21553):**

```lm2
db\sql\apr_util\dbd_init(input_pool)
```

**Реализация C:** [apr_dbd.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-90)

Источник: [apr_dbd.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:21547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21547) · [apr_dbd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:21547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21547)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ecdcc3ba5f672b2d"></a>
## `apr_dbd_name`

apr_dbd_name: узнать имя драйвера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )
```

**Результат:** - имя

**Форма вызова [`apr_dbd_name`](../db.lm2#L21565):**

```lm2
db\sql\apr_util\dbd_name(input_driver)
```

**Реализация C:** [apr_dbd.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-282)

Источник: [apr_dbd.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-170) · [Адаптер LMX: db.lm2:21558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21558) · [apr_dbd.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-175) · [Адаптер LMX: db.lm2:21558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21558)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3913aa85c9090c39"></a>
## `apr_dbd_native_handle`

apr_dbd_native_handle: получить собственный handle базовой базы данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - Ручка apr_dbd |

**Тип результата LMX:** `@`.

```c
APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

**Результат:** - родная ручка

**Форма вызова [`apr_dbd_native_handle`](../db.lm2#L21191):**

```lm2
db\sql\apr_util\dbd_native_handle(input_driver input_handle)
```

**Реализация C:** [apr_dbd.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-287)

Источник: [apr_dbd.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-177) · [Адаптер LMX: db.lm2:21182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21182) · [apr_dbd.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:21182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_82aed1ebad0c77a3"></a>
## `apr_dbd_num_cols`

apr_dbd_num_cols: получить количество столбцов в наборе результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - набор результатов. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

**Результат:** количество столбцов

**Форма вызова [`apr_dbd_num_cols`](../db.lm2#L21104):**

```lm2
db\sql\apr_util\dbd_num_cols(input_driver input_res)
```

**Реализация C:** [apr_dbd.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-322)

Источник: [apr_dbd.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-290) · [Адаптер LMX: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095) · [apr_dbd.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-296) · [Адаптер LMX: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d5a16780e10b13f9"></a>
## `apr_dbd_num_tuples`

apr_dbd_num_tuples: получить количество строк в наборе результатов синхронного выбора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `res` | `@apr_dbd_results_t` | - набор результатов. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

**Результат:** количество строк или -1, если результаты асинхронные

**Форма вызова [`apr_dbd_num_tuples`](../db.lm2#L21112):**

```lm2
db\sql\apr_util\dbd_num_tuples(input_driver input_res)
```

**Реализация C:** [apr_dbd.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-328)

Источник: [apr_dbd.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095) · [apr_dbd.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-306) · [Адаптер LMX: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dc9920e6c348060"></a>
## `apr_dbd_open`

apr_dbd_open: открыть соединение с серверной частью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - структура драйвера. |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `params` | `const: @char` | - argument драйвера (зависят от реализации) |
| `handle` | `@@apr_dbd_t` | - pointer на handle возврата |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )
```

**Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

**Форма вызова [`apr_dbd_open`](../db.lm2#L21312):**

```lm2
db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: apr_dbd_open_ex

</details>

**Реализация C:** [apr_dbd.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-235)

Источник: [apr_dbd.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:21299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21299) · [apr_dbd.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-155) · [Адаптер LMX: db.lm2:21299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_75d9368837832de1"></a>
## `apr_dbd_open_ex`

apr_dbd_open_ex: открыть соединение с серверной частью.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - структура драйвера. |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `params` | `const: @char` | - argument драйвера (зависят от реализации) |
| `handle` | `@@apr_dbd_t` | - pointer на handle возврата |
| `error` | `const: @@char` | - описательная ошибка. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open_ex ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle , const char * * error )
```

**Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

**Форма вызова [`apr_dbd_open_ex`](../db.lm2#L21294):**

```lm2
db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PostgreSQL: параметры передаются непосредственно в function PQconnectdb() (более подробную информацию о синтаксисе см. в документации PostgreSQL). SQLite2: параметры разделяются на двоеточие: первая часть используется как имя файла, а вторая часть преобразуется в integer и используется как файловый режим. SQLite3: параметры передаются непосредственно в function sqlite3_open() как имя файла, который нужно открыть (более подробную информацию можно найти в документации по SQLite3).

Oracle: параметры могут иметь ключи "user", "pass", "dbname"  и "server", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой. MySQL: параметры могут иметь ключи "host", "port", "user", "pass",
"dbname", "sock", "flags" "fldsz", "group"  и "reconnect", за каждым из которых следует знак равенства и значение.

Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой. На данный момент "flags" может распознавать только CLIENT_FOUND_ROWS (подробности см. в руководстве MySQL). Значение, связанное с "fldsz", определяет максимальный объем memory (в byte) для каждого field в наборе результатов подготовленных операторов.

По умолчанию это значение 1 MB. . Значение, связанное с "group", определяет, какую группу из файла конфигурации использовать (см. параметр MYSQL_READ_DEFAULT_GROUP function mysql_options() в руководстве MySQL). По умолчанию для параметра Reconnect установлено значение 1 (т. е. true).

</details>

**Реализация C:** [apr_dbd.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-213)

Источник: [apr_dbd.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:21279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21279) · [apr_dbd.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:21279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21279)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4da9dde6840d4781"></a>
## `apr_dbd_pbquery`

apr_dbd_pbquery: запрос с использованием подготовленного оператора + двоичные аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `args` | `const: @@` | - двоичные аргументы для подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pbquery`](../db.lm2#L21435):**

```lm2
db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
```

**Реализация C:** [apr_dbd.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-523)

Источник: [apr_dbd.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-466) · [Адаптер LMX: db.lm2:21418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21418) · [apr_dbd.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-476) · [Адаптер LMX: db.lm2:21418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6758ed56751e4344"></a>
## `apr_dbd_pbselect`

apr_dbd_pbselect: выберите, используя подготовленный оператор + двоичные аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `args` | `const: @@` | - двоичные аргументы для подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pbselect`](../db.lm2#L21477):**

```lm2
db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
```

**Реализация C:** [apr_dbd.c:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-532)

Источник: [apr_dbd.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-481) · [Адаптер LMX: db.lm2:21458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21458) · [apr_dbd.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-492) · [Адаптер LMX: db.lm2:21458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21458)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4306b2ba5257e0f7"></a>
## `apr_dbd_pquery`

apr_dbd_pquery: запрос с использованием подготовленного оператора + аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const: @@char` | - аргументы подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pquery`](../db.lm2#L21413):**

```lm2
db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
```

**Реализация C:** [apr_dbd.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-478)

Источник: [apr_dbd.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-401) · [Адаптер LMX: db.lm2:21394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21394) · [apr_dbd.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:21394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21394)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ca87bd9112208903"></a>
## `apr_dbd_prepare`

apr_dbd_prepare: подготовить заявление

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения результата |
| `handle` | `@apr_dbd_t` | - связь |
| `query` | `const: @char` | - запрос SQL |
| `label` | `const: @char` | - Ярлык для подготовленного заявления. используйте NULL для временных подготовленных операторов (например, в запросе в httpd) |
| `statement` | `@@apr_dbd_prepared_t` | - заявление подготовить.  Может указывать на ноль при входе. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_prepare ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * query , const char * label , apr_dbd_prepared_t * * statement )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_prepare`](../db.lm2#L21389):**

```lm2
db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для указания parameter подготовленного запроса используйте \%s, \%d и т.д.
(полный список см. ниже) вместо синтаксиса parameter, специфичных для базы данных (например, для PostgreSQL это будет $1, $2, , для SQLite3 это будет ?
и т. д.). Например: "SELECT name FROM customers WHERE name=%s" будет запросом, который понимает эта function.

Вот полный список спецификаторов format, которые понимает эта function, и чему они соответствуют в SQL: \%hhd (TINY INT), \%hhu (UNSIGNED
TINY INT), \%hd (SHORT), \%hu (UNSIGNED SHORT), \%d (INT), \%u (UNSIGNED
INT), \%ld (LONG), \%lu (UNSIGNED LONG), \%lld (LONG LONG), \%llu (UNSIGNED LONG LONG), \%f (FLOAT, REAL), \%lf (DOUBLE PRECISION), \%s) (VARCHAR), \%pDt (TEXT), \%pDi (TIME), \%pDd (DATE), \%pDa (DATETIME),
\%pDs (TIMESTAMP), \%pDz (TIMESTAMP WITH TIME ZONE), \%pDb (BLOB), \%pDc
(CLOB) and \%pDn (NULL).

Не все базы данных поддерживают все эти type, поэтому базовый драйвер будет пытаться использовать "best match", где это возможно. Символ \%, за которым следует любая буква, не указанная в приведенном выше списке, будет интерпретироваться как VARCHAR (т. е. \%s).

</details>

**Реализация C:** [apr_dbd.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-367)

Источник: [apr_dbd.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:21371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21371) · [apr_dbd.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-395) · [Адаптер LMX: db.lm2:21371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21371)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_301b14438ea34b9d"></a>
## `apr_dbd_pselect`

apr_dbd_pselect: выберите с помощью подготовленного оператора + аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `@apr_dbd_prepared_t` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const: @@char` | - аргументы подготовленного оператора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_pselect`](../db.lm2#L21526):**

```lm2
db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
```

**Реализация C:** [apr_dbd.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-487)

Источник: [apr_dbd.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-417) · [Адаптер LMX: db.lm2:21505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21505) · [apr_dbd.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-429) · [Адаптер LMX: db.lm2:21505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21505)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6de3d6ed4849493a"></a>
## `apr_dbd_pvbquery`

apr_dbd_pvbquery: запрос с использованием подготовленного оператора + двоичные аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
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

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvbquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

... - список varargs двоичных аргументов

</details>

**Реализация C:** [apr_dbd.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-541)

Источник: [apr_dbd.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-498) · [Описание LMX: platform_extra_apr_util.lmx:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-263) · [apr_dbd.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-508) · [Описание LMX: platform_extra_apr_util.lmx:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-263)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c66a9a5a109a231a"></a>
## `apr_dbd_pvbselect`

apr_dbd_pvbselect: выберите, используя подготовленный оператор + двоичные аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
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

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvbselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

... - список varargs двоичных аргументов

</details>

**Реализация C:** [apr_dbd.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-554)

Источник: [apr_dbd.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-513) · [Описание LMX: platform_extra_apr_util.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-264) · [apr_dbd.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-524) · [Описание LMX: platform_extra_apr_util.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6be10522cff7f7dd"></a>
## `apr_dbd_pvquery`

apr_dbd_pvquery: запрос с использованием подготовленного оператора + аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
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

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

... - список переменных аргументов

</details>

**Реализация C:** [apr_dbd.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-496)

Источник: [apr_dbd.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-434) · [Описание LMX: platform_extra_apr_util.lmx:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-265) · [apr_dbd.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-444) · [Описание LMX: platform_extra_apr_util.lmx:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dad671ab628af7bd"></a>
## `apr_dbd_pvselect`

apr_dbd_pvselect: выберите с помощью подготовленного оператора + аргументы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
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

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова `apr_dbd_pvselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

... - список переменных аргументов

</details>

**Реализация C:** [apr_dbd.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-509)

Источник: [apr_dbd.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-449) · [Описание LMX: platform_extra_apr_util.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-266) · [apr_dbd.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-460) · [Описание LMX: platform_extra_apr_util.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2dfcaea9b96b059f"></a>
## `apr_dbd_query`

apr_dbd_query: выполнить запрос SQL, который не возвращает набор результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `handle` | `@apr_dbd_t` | - связь |
| `nrows` | `@int` | - количество затронутых строк. |
| `statement` | `const: @char` | - оператор SQL для выполнения |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_query`](../db.lm2#L21226):**

```lm2
db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
```

**Реализация C:** [apr_dbd.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-307)

Источник: [apr_dbd.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:21213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21213) · [apr_dbd.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:21213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21213)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_62a68b8865d915f3"></a>
## `apr_dbd_select`

apr_dbd_select: выполнить запрос SQL, который возвращает набор результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для распределения набора результатов |
| `handle` | `@apr_dbd_t` | - связь |
| `res` | `@@apr_dbd_results_t` | - pointer на pointer набора результатов.  При входе может указывать на NULL. |
| `statement` | `const: @char` | - оператор SQL для выполнения |
| `random` | `int` | - 1 для поддержки произвольного доступа к результатам (поиск любой строки); 0 для поддержки только циклического перебора результатов по порядку (асинхронный доступ — быстрее) |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_select`](../db.lm2#L21500):**

```lm2
db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
```

**Реализация C:** [apr_dbd.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-314)

Источник: [apr_dbd.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-274) · [Адаптер LMX: db.lm2:21482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21482) · [apr_dbd.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-286) · [Адаптер LMX: db.lm2:21482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21482)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_614a4ae39d730047"></a>
## `apr_dbd_set_dbname`

apr_dbd_set_dbname: выберите имя базы данных. Может быть неактивен, если не поддерживается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - рабочий бассейн |
| `handle` | `@apr_dbd_t` | - связь |
| `name` | `const: @char` | - база данных для выбора |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_set_dbname`](../db.lm2#L21366):**

```lm2
db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
```

**Реализация C:** [apr_dbd.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-300)

Источник: [apr_dbd.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-196) · [Адаптер LMX: db.lm2:21353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21353) · [apr_dbd.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:21353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7db1e1860bf07ebe"></a>
## `apr_dbd_transaction_end`

apr_dbd_transaction_end: завершить транзакцию (фиксация в случае успеха, откат в случае ошибки). Может быть, нет операции.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | Пул APR, связанный с транзакцией базы данных и её очисткой. † |
| `trans` | `@apr_dbd_transaction_t` | - сделка. |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_transaction_end`](../db.lm2#L21542):**

```lm2
db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
```

**Реализация C:** [apr_dbd.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-255)

Источник: [apr_dbd.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-226) · [Адаптер LMX: db.lm2:21531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21531) · [apr_dbd.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:21531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0de1514c4ba9fff3"></a>
## `apr_dbd_transaction_mode_get`

apr_dbd_transaction_mode_get: получить режим транзакции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `trans` | `@apr_dbd_transaction_t` | - сделка |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )
```

**Результат:** способ транзакции

**Форма вызова [`apr_dbd_transaction_mode_get`](../db.lm2#L21240):**

```lm2
db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
```

<a id="worked-capi_0de1514c4ba9fff3"></a>
**Пример на LMX · `apr_dbd_transaction_mode_get`**

Сверим ответ `dbd_transaction_mode_get` с контрольным значением `expected` того же типа.

```lm2
int: observed := db\sql\apr_util\dbd_transaction_mode_get(driver trans)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [apr_dbd.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-263)

Источник: [apr_dbd.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-243) · [Адаптер LMX: db.lm2:21231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21231) · [apr_dbd.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:21231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21231)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f9f461b6f2e2de6"></a>
## `apr_dbd_transaction_mode_set`

apr_dbd_transaction_mode_set: установить режим транзакции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `trans` | `@apr_dbd_transaction_t` | - сделка |
| `mode` | `int` | - новый режим транзакции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )
```

**Результат:** режим транзакции, действующий после звонка

**Форма вызова [`apr_dbd_transaction_mode_set`](../db.lm2#L21256):**

```lm2
db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
```

**Реализация C:** [apr_dbd.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-269)

Источник: [apr_dbd.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:21245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21245) · [apr_dbd.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:21245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21245)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_737c2c23dc136946"></a>
## `apr_dbd_transaction_start`

apr_dbd_transaction_start: начать транзакцию. Может быть, нет операции.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - водитель |
| `pool` | `@apr_pool_t` | - пул для использования сообщений об ошибках (если таковые имеются). |
| `handle` | `@apr_dbd_t` | - соединение с БД |
| `trans` | `@@apr_dbd_transaction_t` | - ptr к транзакции.  Может быть нулевым при входе |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )
```

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова [`apr_dbd_transaction_start`](../db.lm2#L21453):**

```lm2
db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что режимы транзакций, устанавливаемые вызовом apr_dbd_transaction_mode_set(), будут влиять на все вызовы запроса/выбора в транзакции. По умолчанию любая ошибка в запросе/выборе во время транзакции приведет к тому, что транзакция унаследует error code, и любые дальнейшие вызовы запроса/выбора немедленно завершатся ошибкой. Переведите транзакцию в режим «игнорировать ошибки " mode to avoid that. Use "rollback», чтобы выполнить явный откат.

</details>

**Реализация C:** [apr_dbd.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-242)

Источник: [apr_dbd.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:21440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21440) · [apr_dbd.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-221) · [Адаптер LMX: db.lm2:21440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7026fee57f8e0ae9"></a>
## `apr_dbm_close`

Закройте файл dbm, ранее открытый apr_dbm_open.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных, которую нужно закрыть |

```c
APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_close`](../db.lm2#L818):**

```lm2
db\apr_util\dbm_close(input_dbm)
```

**Реализация C:** [apr_dbm.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-215)

Источник: [apr_dbm.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-813) · [apr_dbm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_24b7bb54c796a78b"></a>
## `apr_dbm_delete`

Удаление значения record dbm по ключу Удаление несуществующей record не является ошибкой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Ключевые данные record, которую нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_delete`](../db.lm2#L233):**

```lm2
db\apr_util\dbm_delete(input_dbm input_key)
```

<a id="worked-capi_24b7bb54c796a78b"></a>
**Пример на LMX · `apr_dbm_delete`**

Вызовем `dbm_delete` один раз и сравним код с ожидаемым для этого случая.

```lm2
db\apr_util\apr_status_t: observed := db\apr_util\dbm_delete(dbm key)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [apr_dbm.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-232)

Источник: [apr_dbm.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-225) · [apr_dbm.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-225)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_edb335f19c671368"></a>
## `apr_dbm_exists`

Поиск ключа в базе данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `key` | `apr_datum_t` | Данные, описывающие ключ к тестированию |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_dbm_exists`](../db.lm2#L245):**

```lm2
db\apr_util\dbm_exists(input_dbm input_key)
```

**Реализация C:** [apr_dbm.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-237)

Источник: [apr_dbm.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-237) · [apr_dbm.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-237)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7f2bb196cb2228e3"></a>
## `apr_dbm_fetch`

Получить значение record dbm по ключу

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_fetch`](../db.lm2#L275):**

```lm2
db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
```

**Реализация C:** [apr_dbm.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-220)

Источник: [apr_dbm.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-265) · [apr_dbm.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-265)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_512008832dec1efe"></a>
## `apr_dbm_firstkey`

Получить первый ключ record из базы данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `pkey` | `@apr_datum_t` | Ключевые данные первой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_firstkey`](../db.lm2#L288):**

```lm2
db\apr_util\dbm_firstkey(input_dbm input_pkey)
```

**Реализация C:** [apr_dbm.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-242)

Источник: [apr_dbm.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-280) · [apr_dbm.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-158) · [Адаптер LMX: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_606fbf4113556aaa"></a>
## `apr_dbm_freedatum`

Заранее выбросьте всю memory, связанную с apr_datum_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `data` | `apr_datum_t` | Данные для освобождения. |

```c
APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_freedatum`](../db.lm2#L221):**

```lm2
db\apr_util\dbm_freedatum(input_dbm input_data)
```

**Реализация C:** [apr_dbm.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-252)

Источник: [apr_dbm.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-167) · [Адаптер LMX: db.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-214) · [apr_dbm.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-214)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d05e60315cfecc43"></a>
## `apr_dbm_get_usednames`

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для распределения used1 и used2. |
| `pathname` | `const: @char` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const: @@char` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const: @@char` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

```c
APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_dbm_get_usednames`](../db.lm2#L638):**

```lm2
db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
```

**Реализация C:** [apr_dbm.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-288)

Источник: [apr_dbm.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-205) · [Адаптер LMX: db.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-624) · [apr_dbm.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-217) · [Адаптер LMX: db.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-624)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_97f5c7a50d6273a9"></a>
## `apr_dbm_get_usednames_ex`

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для распределения used1 и used2. |
| `type` | `const: @char` | type DBM, о котором вам нужна информация @see apr_dbm_open_ex. |
| `pathname` | `const: @char` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const: @@char` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const: @@char` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )
```

**Результат:** Ошибка, если указанный type недействителен.

**Форма вызова [`apr_dbm_get_usednames_ex`](../db.lm2#L619):**

```lm2
db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
```

**Реализация C:** [apr_dbm.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-272)

Источник: [apr_dbm.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-185) · [Адаптер LMX: db.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-601) · [apr_dbm.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-199) · [Адаптер LMX: db.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-601)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0f108be064c1a753"></a>
## `apr_dbm_geterror`

Сообщайте дополнительную информацию в случае сбоя function apr_dbm.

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

**Результат:** parameter errbuf для удобства.

**Форма вызова [`apr_dbm_geterror`](../db.lm2#L313):**

```lm2
db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
```

**Реализация C:** [apr_dbm.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-257)

Источник: [apr_dbm.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-300) · [apr_dbm.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0e2e91b990ac8996"></a>
## `apr_dbm_nextkey`

Получить следующий ключ record из базы данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@apr_dbm_t` | База данных |
| `pkey` | `@apr_datum_t` | Ключевые данные следующей record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_nextkey`](../db.lm2#L295):**

```lm2
db\apr_util\dbm_nextkey(input_dbm input_pkey)
```

**Реализация C:** [apr_dbm.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-247)

Источник: [apr_dbm.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-280) · [apr_dbm.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-165) · [Адаптер LMX: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fdf570a0e1102c99"></a>
## `apr_dbm_open`

Откройте файл dbm по имени файла. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | Недавно открытая база данных |
| `name` | `const: @char` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `@apr_pool_t` | Пул, который будет использоваться при создании базы данных |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_open`](../db.lm2#L758):**

```lm2
db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
```

**Реализация C:** [apr_dbm.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-208)

Источник: [apr_dbm.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-741) · [apr_dbm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-741)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_44e6098ad66969fb"></a>
## `apr_dbm_open_ex`

Откройте файл dbm по имени файла и type DBM. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов. В apr-util 0.9 и 1.x type arg был нечувствителен к регистру. Это было крайне неэффективно, и начиная с 2.x имя базы данных должно быть указано в правильном регистре (нижний регистр для всех связанных поставщиков).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | Недавно открытая база данных |
| `type` | `const: @char` | type DBM (не все могут быть доступны во время выполнения)  db для файлов Berkeley DB gdbm для файлов GDBM ndbm для файлов NDBM sdbm для файлов SDBM (всегда доступен) default для type DBM по умолчанию |
| `name` | `const: @char` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `@apr_pool_t` | Пул, который будет использоваться при создании базы данных |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_open_ex`](../db.lm2#L785):**

```lm2
db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
```

**Реализация C:** [apr_dbm.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-193)

Источник: [apr_dbm.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-763) · [apr_dbm.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-763)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_759a2985990f25c3"></a>
## `apr_dbm_store`

Сохранение значения record dbm по ключу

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dbm_store`](../db.lm2#L260):**

```lm2
db\apr_util\dbm_store(input_dbm input_key input_value)
```

**Реализация C:** [apr_dbm.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-226)

Источник: [apr_dbm.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-250) · [apr_dbm.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f8d951be2bf15aaa"></a>
## `apr_dynamic_fn_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const: @char` | Имя дополнительной функции в реестре для регистрации или получения. † |
| `pfn` | `@apr_opt_fn_t` | Реализация функции для публикации под именем в реестре дополнительных функций. † |

```c
APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_dynamic_fn_register`](../os.lm2#L1904):**

```lm2
os\apr_util\dynamic_fn_register(input_szName input_pfn)
```

**Реализация C:** [apr_hooks.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-384)

Источник: [apr_optional.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1898) · [apr_optional.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-61) · [Адаптер LMX: os.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1898)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_574657af30eabda2"></a>
## `apr_dynamic_fn_retrieve`

Частная function! не используйте!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const: @char` | Имя дополнительной функции в реестре для регистрации или получения. † |

**Тип результата LMX:** `@apr_opt_fn_t`.

```c
APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )
```

**Нативный результат:** `apr_opt_fn_t *`.

**Форма вызова [`apr_dynamic_fn_retrieve`](../os.lm2#L1837):**

```lm2
os\apr_util\dynamic_fn_retrieve(input_szName)
```

**Реализация C:** [apr_hooks.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-373)

Источник: [apr_optional.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-75) · [Адаптер LMX: os.lm2:1831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1831) · [apr_optional.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=ru#line-78) · [Адаптер LMX: os.lm2:1831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1831)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2798b17fcef3bf4"></a>
## `apr_hook_debug_show`

Выведите всю информацию о текущем хуке. Это используется в целях отладки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const: @char` | Название крючка |
| `aszPre` | `const_char_ptr_const_ptr` | Все function в array-предшественнике |
| `aszSucc` | `const_char_ptr_const_ptr` | Все function в array-преемнике |

```c
APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_debug_show`](../os.lm2#L1893):**

```lm2
os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
```

**Реализация C:** [apr_hooks.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-286)

Источник: [apr_hooks.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-337) · [Адаптер LMX: os.lm2:1884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1884) · [apr_hooks.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-344) · [Адаптер LMX: os.lm2:1884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1884)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bad3f18a02484903"></a>
## `apr_hook_deregister_all`

Удалить все зарегистрированные на данный момент function.

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_deregister_all ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_deregister_all`](../os.lm2#L1960):**

```lm2
os\apr_util\hook_deregister_all()
```

**Реализация C:** [apr_hooks.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-266)

Источник: [apr_hooks.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-348) · [Адаптер LMX: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955) · [apr_hooks.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-351) · [Адаптер LMX: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f57e94f41348b69"></a>
## `apr_hook_sort_all`

Сортировка всех зарегистрированных function для данного хука.

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_sort_all ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_sort_all`](../os.lm2#L1966):**

```lm2
os\apr_util\hook_sort_all()
```

**Реализация C:** [apr_hooks.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-244)

Источник: [apr_hooks.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-332) · [Адаптер LMX: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955) · [apr_hooks.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-335) · [Адаптер LMX: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1955)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_140d5b89a8157590"></a>
## `apr_hook_sort_register`

Зарегистрируйте function-перехватчик для сортировки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szHookName` | `const: @char` | Имя хука, для которого зарегистрирована function. |
| `aHooks` | `@@apr_array_header_t` | array, в котором хранятся все function для этого хука. |

```c
APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_hook_sort_register`](../os.lm2#L1916):**

```lm2
os\apr_util\hook_sort_register(input_szHookName input_aHooks)
```

**Реализация C:** [apr_hooks.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-229)

Источник: [apr_hooks.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-325) · [Адаптер LMX: os.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1909) · [apr_hooks.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=ru#line-330) · [Адаптер LMX: os.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1909)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_efbec99ade192405"></a>
## `apr_ldap_is_ldap_url`

Это URL URL-адрес ldap? ldap://

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const: @char` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldap_url`](../os.lm2#L1847):**

```lm2
os\apr_util\ldap_is_ldap_url(input_url)
```

<a id="worked-capi_efbec99ade192405"></a>
**Пример на LMX · `apr_ldap_is_ldap_url`**

Сохраним ответ `ldap_is_ldap_url` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
int: flag := os\apr_util\ldap_is_ldap_url(url)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [apr_ldap_url.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-117)

Источник: [apr_ldap_url.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-70) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3ed1f46050fa5750"></a>
## `apr_ldap_is_ldapi_url`

Это URL URL-адрес socket ldap? лдапи://

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const: @char` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldapi_url`](../os.lm2#L1853):**

```lm2
os\apr_util\ldap_is_ldapi_url(input_url)
```

**Реализация C:** [apr_ldap_url.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-157)

Источник: [apr_ldap_url.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-86) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02b19af014b32af1"></a>
## `apr_ldap_is_ldaps_url`

Это URL URL-адрес SSL ldap? ldaps://

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const: @char` | URL-адрес для проверки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_is_ldaps_url`](../os.lm2#L1859):**

```lm2
os\apr_util\ldap_is_ldaps_url(input_url)
```

**Реализация C:** [apr_ldap_url.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-137)

Источник: [apr_ldap_url.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841) · [apr_ldap_url.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2024a8a47aa497c8"></a>
## `apr_ldap_rebind_add`

APR LDAP rebind_add function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `ld` | `@LDAP` | Соединительная ручка LDAP |
| `bindDN` | `const: @char` | Привязка DN будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |
| `bindPW` | `const: @char` | Пароль привязки, который будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )
```

**Нативный результат:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова `apr_ldap_rebind_add`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function создает запись перекрестной ссылки для указанного соединения ldap. callback повторной привязки будет искать это соединение ldap, чтобы получить bindDN и bindPW для использования в любых привязках во время отслеживания рефералов.

Эта function добавит callback к переданному handle LDAP.

В пуле регистрируется очистка, позволяющая удалить эту запись при удалении пула. В качестве альтернативы можно вызвать apr_ldap_rebind_remove() для явного удаления записи по желанию.

</details>

**Реализация C — варианты исходников:** [apr_ldap_rebind.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-98) · [apr_ldap_stub.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-126)

Источник: [apr_ldap_rebind.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-54) · [Описание LMX: platform_extra_apr_util.lmx:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-299) · [apr_ldap_rebind.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-75) · [Описание LMX: platform_extra_apr_util.lmx:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e1f4fa297c19e7b4"></a>
## `apr_ldap_rebind_remove`

APR LDAP rebind_remove function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ld` | `@LDAP` | Соединительная ручка LDAP |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )
```

**Нативный результат:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова `apr_ldap_rebind_remove`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function удаляет запись перекрестной ссылки повторной привязки для указанного соединения ldap.

Если эта function не удалена явно, она будет вызываться автоматически при очистке пула.

</details>

**Реализация C — варианты исходников:** [apr_ldap_rebind.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-156) · [apr_ldap_stub.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=ru#line-135)

Источник: [apr_ldap_rebind.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-80) · [Описание LMX: platform_extra_apr_util.lmx:301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-301) · [apr_ldap_rebind.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=ru#line-91) · [Описание LMX: platform_extra_apr_util.lmx:301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-301)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9a39d891d8398ac"></a>
## `apr_ldap_url_parse`

Разобрать LDAP URL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `url_in` | `const: @char` | URL для анализа. |
| `ludpp` | `@@apr_ldap_url_desc_t` | structure для возврата взорванного URL |
| `result_err` | `@@apr_ldap_err_t` | structure результата операции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_url_parse`](../os.lm2#L1933):**

```lm2
os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
```

**Реализация C:** [apr_ldap_url.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-582)

Источник: [apr_ldap_url.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-100) · [Адаптер LMX: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921) · [apr_ldap_url.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-107) · [Адаптер LMX: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bec7663d376d29b6"></a>
## `apr_ldap_url_parse_ext`

Разобрать LDAP URL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для использования |
| `url_in` | `const: @char` | URL для анализа. |
| `ludpp` | `@@apr_ldap_url_desc_t` | structure для возврата взорванного URL |
| `result_err` | `@@apr_ldap_err_t` | structure результата операции |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_ldap_url_parse_ext`](../os.lm2#L1942):**

```lm2
os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
```

**Реализация C:** [apr_ldap_url.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=ru#line-259)

Источник: [apr_ldap_url.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-88) · [Адаптер LMX: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921) · [apr_ldap_url.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1921)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e62a922beaef536"></a>
## `apr_md4`

Вычисление дайджеста MD4

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `@[]uchar` | Дайджест MD4 |
| `input` | `const: @uchar` | блок сообщений для использования |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4`](../hash.lm2#L295):**

```lm2
hash\apr_util\md4(input_digest input_input input_inputLen)
```

**Реализация C:** [apr_md4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-280)

Источник: [apr_md4.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-120) · [Адаптер LMX: hash.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-285) · [apr_md4.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-126) · [Адаптер LMX: hash.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-285)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14fdb0e8c57c6028"></a>
## `apr_md4_final`

Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `@[]uchar` | Финальный дайджест MD4 |
| `context` | `@apr_md4_ctx_t` | Контент MD4 мы дорабатываем. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_final`](../hash.lm2#L308):**

```lm2
hash\apr_util\md4_final(input_digest input_context)
```

**Реализация C:** [apr_md4.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-246)

Источник: [apr_md4.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-110) · [Адаптер LMX: hash.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-300) · [apr_md4.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-116) · [Адаптер LMX: hash.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c98dc22cfc652bad"></a>
## `apr_md4_init`

MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | context MD4 для инициализации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_init`](../hash.lm2#L413):**

```lm2
hash\apr_util\md4_init(input_context)
```

<a id="worked-capi_c98dc22cfc652bad"></a>
**Пример на LMX · `apr_md4_init`**

Вызовем `md4_init` один раз и сравним код с ожидаемым для этого случая.

```lm2
hash\apr_util\apr_status_t: observed := hash\apr_util\md4_init(context)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [apr_md4.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-114)

Источник: [apr_md4.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-80) · [Адаптер LMX: hash.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-407) · [apr_md4.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-84) · [Адаптер LMX: hash.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3b3cf4cec83b1962"></a>
## `apr_md4_set_xlate`

Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | Содержимое MD4, для которого необходимо настроить перевод. |
| `xlate` | `@apr_xlate_t` | handle перевода, используемый для этого context MD4. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_set_xlate`](../hash.lm2#L222):**

```lm2
hash\apr_util\md4_set_xlate(input_context input_xlate)
```

**Реализация C:** [apr_md4.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-136)

Источник: [apr_md4.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-213) · [apr_md4.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-93) · [Адаптер LMX: hash.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-213)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_55407dfe1f9da87b"></a>
## `apr_md4_update`

MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | Содержимое MD4 для обновления. |
| `input` | `const: @uchar` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md4_update`](../hash.lm2#L208):**

```lm2
hash\apr_util\md4_update(input_context input_input input_inputLen)
```

**Реализация C:** [apr_md4.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=ru#line-160)

Источник: [apr_md4.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-197) · [apr_md4.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=ru#line-106) · [Адаптер LMX: hash.lm2:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-197)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1ab1e4ac11333a53"></a>
## `apr_md5`

MD5 за один шаг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `@[]uchar` | Финальный дайджест MD5 |
| `input` | `const: @` | Блок сообщений, который нужно использовать |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5`](../hash.lm2#L323):**

```lm2
hash\apr_util\md5(input_digest input_input input_inputLen)
```

**Реализация C:** [apr_md5.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-321)

Источник: [apr_md5.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-122) · [Адаптер LMX: hash.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-313) · [apr_md5.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-128) · [Адаптер LMX: hash.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1675876de42f295f"></a>
## `apr_md5_encode`

Зашифруйте пароль, используя алгоритм MD5.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `password` | `const: @char` | Пароль для кодирования |
| `salt` | `const: @char` | Соляная string, используемая для кодирования. |
| `result` | `@char` | string для хранения закодированного пароля. |
| `nbytes` | `apr_size_t` | Размер buffer результатов |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_encode`](../hash.lm2#L108):**

```lm2
hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
```

**Реализация C:** [apr_md5.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-504)

Источник: [apr_md5.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-132) · [Адаптер LMX: hash.lm2:96](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-96) · [apr_md5.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-139) · [Адаптер LMX: hash.lm2:96](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-96)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a44d7ef737ab2cb6"></a>
## `apr_md5_final`

Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `@[]uchar` | Финальный дайджест MD5 |
| `context` | `@apr_md5_ctx_t` | Контент MD5 мы дорабатываем. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_final`](../hash.lm2#L336):**

```lm2
hash\apr_util\md5_final(input_digest input_context)
```

**Реализация C:** [apr_md5.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-288)

Источник: [apr_md5.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-113) · [Адаптер LMX: hash.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-328) · [apr_md5.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-119) · [Адаптер LMX: hash.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cb9b413e34888401"></a>
## `apr_md5_init`

MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | context MD5 для инициализации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_init`](../hash.lm2#L424):**

```lm2
hash\apr_util\md5_init(input_context)
```

**Реализация C:** [apr_md5.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-145)

Источник: [apr_md5.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-418) · [apr_md5.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-91) · [Адаптер LMX: hash.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_234d00a809100534"></a>
## `apr_md5_set_xlate`

Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | Содержимое MD5, для которого необходимо настроить перевод. |
| `xlate` | `@apr_xlate_t` | handle перевода, используемый для этого context MD5. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_set_xlate`](../hash.lm2#L252):**

```lm2
hash\apr_util\md5_set_xlate(input_context input_xlate)
```

**Реализация C:** [apr_md5.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-163)

Источник: [apr_md5.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-93) · [Адаптер LMX: hash.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-243) · [apr_md5.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-243)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f3ad172afc5d1165"></a>
## `apr_md5_update`

MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | Содержимое MD5 для обновления. |
| `input` | `const: @` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_md5_update`](../hash.lm2#L238):**

```lm2
hash\apr_util\md5_update(input_context input_input input_inputLen)
```

**Реализация C:** [apr_md5.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=ru#line-278)

Источник: [apr_md5.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-102) · [Адаптер LMX: hash.lm2:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-227) · [apr_md5.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-109) · [Адаптер LMX: hash.lm2:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-227)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95b2ceac299340d7"></a>
## `apr_memcache_add`

Добавляет значение по ключу на сервере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const: apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ уже существует на сервере.

**Форма вызова [`apr_memcache_add`](../db.lm2#L460):**

```lm2
db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**Реализация C:** [apr_memcache.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-706)

Источник: [apr_memcache.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-298) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443) · [apr_memcache.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc65b67bace5e8c0"></a>
## `apr_memcache_add_multget_key`

Добавьте ключ в хэш для запроса multiget, если хэш (*значение) равен NULL, он будет создан.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data_pool` | `@apr_pool_t` | пул, из которого создаются хэши и их элементы |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `values` | `@@apr_hash_t` | хеш ключей и значений, к которым будет добавлен этот ключ |

```c
APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_memcache_add_multget_key`](../db.lm2#L652):**

```lm2
db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
```

**Реализация C:** [apr_memcache.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1147)

Источник: [apr_memcache.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-643) · [apr_memcache.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-643)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_92aa75cf9e6612c8"></a>
## `apr_memcache_add_server`

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `server` | `@apr_memcache_server_t` | Сервер для добавления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_add_server`](../db.lm2#L515):**

```lm2
db\apr_util\memcache_add_server(input_mc input_server)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

</details>

**Реализация C:** [apr_memcache.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-132)

Источник: [apr_memcache.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-507) · [apr_memcache.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-507)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_64982c7826ce7213"></a>
## `apr_memcache_create`

Создает новый клиентский object memcached.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_create`](../db.lm2#L571):**

```lm2
db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
```

**Реализация C:** [apr_memcache.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-448)

Источник: [apr_memcache.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-225) · [Адаптер LMX: db.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-559) · [apr_memcache.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_603189dd797aa704"></a>
## `apr_memcache_decr`

Уменьшает значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `@apr_uint32_t` | новое значение после уменьшения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_decr`](../db.lm2#L374):**

```lm2
db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
```

**Реализация C:** [apr_memcache.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1043)

Источник: [apr_memcache.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-362) · [apr_memcache.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-362) · [Адаптер LMX: db.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7da03f3e2e1c21e3"></a>
## `apr_memcache_delete`

Удаляет ключ с сервера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_delete`](../db.lm2#L421):**

```lm2
db\apr_util\memcache_delete(input_mc input_key input_timeout)
```

**Реализация C:** [apr_memcache.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-889)

Источник: [apr_memcache.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-411) · [apr_memcache.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-411)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_77abd9a50fb77688"></a>
## `apr_memcache_disable_server`

Отключить сервер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `ms` | `@apr_memcache_server_t` | Сервер для отключения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_disable_server`](../db.lm2#L496):**

```lm2
db\apr_util\memcache_disable_server(input_mc input_ms)
```

**Реализация C:** [apr_memcache.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-283)

Источник: [apr_memcache.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-196) · [Адаптер LMX: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-488) · [apr_memcache.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-488)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29c17075638c577f"></a>
## `apr_memcache_enable_server`

Позволяет снова использовать сервер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `ms` | `@apr_memcache_server_t` | Сервер для активации |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_enable_server`](../db.lm2#L503):**

```lm2
db\apr_util\memcache_enable_server(input_mc input_ms)
```

**Реализация C:** [apr_memcache.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-271)

Источник: [apr_memcache.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-187) · [Адаптер LMX: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-488) · [apr_memcache.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-192) · [Адаптер LMX: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-488)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_456f4df0fd1e0324"></a>
## `apr_memcache_find_server`

Находит object сервера на основе пары имя хоста/порт.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `host` | `const: @char` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )
```

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова [`apr_memcache_find_server`](../db.lm2#L406):**

```lm2
db\apr_util\memcache_find_server(input_mc input_host input_port)
```

**Реализация C:** [apr_memcache.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-210)

Источник: [apr_memcache.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-176) · [Адаптер LMX: db.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-395) · [apr_memcache.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-395)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2b6d3fc64f9f5bce"></a>
## `apr_memcache_find_server_hash`

Выбирает сервер на основе хеша

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `hash` | `const: apr_uint32_t` | Хешированное значение ключа |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )
```

**Результат:** сервер, который контролирует указанный хэш

**Форма вызова [`apr_memcache_find_server_hash`](../db.lm2#L357):**

```lm2
db\apr_util\memcache_find_server_hash(input_mc input_hash)
```

<a id="worked-capi_2b6d3fc64f9f5bce"></a>
**Пример на LMX · `apr_memcache_find_server_hash`**

Сохраним адрес, возвращённый `memcache_find_server_hash`, и проверим его перед обращением к данным.

```lm2
@db\apr_util\apr_memcache_server_t: address := db\apr_util\memcache_find_server_hash(mc hash)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: apr_memcache_hash

</details>

**Реализация C:** [apr_memcache.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-149)

Источник: [apr_memcache.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-348) · [apr_memcache.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d170f44d549ae52"></a>
## `apr_memcache_find_server_hash_default`

выбор сервера, совместимого со стандартным клиентом Perl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `mc` | `@apr_memcache_t` | Пул серверов клиента кэша, из которого хеш ключа выбирает сервер. † |
| `hash` | `const: apr_uint32_t` | Хеш ключа кэша для выбора сервера. † |

**Тип результата LMX:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )
```

**Нативный результат:** `apr_memcache_server_t *`.

**Форма вызова [`apr_memcache_find_server_hash_default`](../db.lm2#L209):**

```lm2
db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
```

**Реализация C:** [apr_memcache.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-160)

Источник: [apr_memcache.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-157) · [Адаптер LMX: db.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-198) · [apr_memcache.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7faa0608d08e93a9"></a>
## `apr_memcache_getp`

Получает значение с сервера, распределяя значение из p

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `p` | `@apr_pool_t` | Бассейн для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@@char` | местоположение выделенного значения |
| `len` | `@apr_size_t` | длина данных на эстафете |
| `flags` | `@apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_getp`](../db.lm2#L536):**

```lm2
db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
```

**Реализация C:** [apr_memcache.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-757)

Источник: [apr_memcache.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-520) · [apr_memcache.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-247) · [Адаптер LMX: db.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-520)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8c3eacb21d55add6"></a>
## `apr_memcache_hash`

Создает хэш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами memcached.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | Используемый клиентский object memcache |
| `data` | `const: @char` | Данные, подлежащие хешированию |
| `data_len` | `const: apr_size_t` | Длина данных для использования |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )
```

**Результат:** crc32 хеш данных

**Форма вызова [`apr_memcache_hash`](../db.lm2#L438):**

```lm2
db\apr_util\memcache_hash(input_mc input_data input_data_len)
```

<a id="worked-capi_8c3eacb21d55add6"></a>
**Пример на LMX · `apr_memcache_hash`**

Соберём входные данные для `memcache_hash` в одном описании метода.

```lm2
ReadMemcacheHash:
    @db\apr_util\apr_memcache_t: mc
    const: @char: data
    const: db\apr_util\apr_size_t: data_len
    return: db\apr_util\apr_uint32_t
    run:
        return: db\apr_util\memcache_hash(mc data data_len)
```

При вызове `run` получим значение типа `apr_uint32_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [apr_memcache.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-566)

Источник: [apr_memcache.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-426) · [apr_memcache.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-426)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_794037e333283ba7"></a>
## `apr_memcache_hash_crc32`

Чистый хеш CRC32. Используется некоторыми клиентами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const: @char` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const: apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_memcache_hash_crc32`](../db.lm2#L184):**

```lm2
db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
```

**Реализация C:** [apr_memcache.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-542)

Источник: [apr_memcache.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-173) · [apr_memcache.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9653edc442fba7e"></a>
## `apr_memcache_hash_default`

хэш, совместимый со стандартным клиентом Perl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const: @char` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const: apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_memcache_hash_default`](../db.lm2#L193):**

```lm2
db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
```

**Реализация C:** [apr_memcache.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-556)

Источник: [apr_memcache.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-173) · [apr_memcache.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-173)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85cb906e34078fa8"></a>
## `apr_memcache_incr`

Увеличивает значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, на которое нужно увеличить |
| `nv` | `@apr_uint32_t` | новое значение после увеличения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_incr`](../db.lm2#L390):**

```lm2
db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
```

**Реализация C:** [apr_memcache.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1028)

Источник: [apr_memcache.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-343) · [Адаптер LMX: db.lm2:378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-378) · [apr_memcache.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-350) · [Адаптер LMX: db.lm2:378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b2fee75698c739e2"></a>
## `apr_memcache_multgetp`

Получает несколько значений с сервера, распределяя значения из p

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_multgetp`](../db.lm2#L554):**

```lm2
db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
```

**Реализация C:** [apr_memcache.c:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1206)

Источник: [apr_memcache.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-541) · [apr_memcache.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_72ee629275c2064b"></a>
## `apr_memcache_replace`

Заменяет значение по ключу на сервере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const: apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ не существовал на сервере.

**Форма вызова [`apr_memcache_replace`](../db.lm2#L472):**

```lm2
db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**Реализация C:** [apr_memcache.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-721)

Источник: [apr_memcache.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-316) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443) · [apr_memcache.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b395613eb883ed7"></a>
## `apr_memcache_server_create`

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `host` | `const: @char` | имя хоста сервера |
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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_server_create`](../db.lm2#L596):**

```lm2
db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: apr_reslist_create

</details>

**Реализация C:** [apr_memcache.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-399)

Источник: [apr_memcache.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-576) · [apr_memcache.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-217) · [Адаптер LMX: db.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7c4ba6470f4f3f72"></a>
## `apr_memcache_set`

Устанавливает значение по ключу на сервере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mc` | `@apr_memcache_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const: apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_set`](../db.lm2#L483):**

```lm2
db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**Реализация C:** [apr_memcache.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-691)

Источник: [apr_memcache.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-282) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443) · [apr_memcache.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-291) · [Адаптер LMX: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8980fbd56ecd6fa2"></a>
## `apr_memcache_stats`

Запросить сервер для получения статистики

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_stats`](../db.lm2#L328):**

```lm2
db\apr_util\memcache_stats(input_ms input_p input_stats)
```

**Реализация C:** [apr_memcache.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1687)

Источник: [apr_memcache.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-427) · [Адаптер LMX: db.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-318) · [apr_memcache.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-433) · [Адаптер LMX: db.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-318)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_04c4c2555bbefdf2"></a>
## `apr_memcache_version`

Запросить версию сервера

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_memcache_version`](../db.lm2#L343):**

```lm2
db\apr_util\memcache_version(input_ms input_p input_baton)
```

**Реализация C:** [apr_memcache.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1059)

Источник: [apr_memcache.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-333) · [apr_memcache.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-374) · [Адаптер LMX: db.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9e37ab8e8043b221"></a>
## `apr_optional_hook_add`

function для реализации макроса APR_OPTIONAL_HOOK

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const: @char` | Название крючка |
| `pfn` | `apr_optional_hook_add_pfn_callback` | pointer на function, которая будет вызвана |
| `aszPre` | `const_char_ptr_const_ptr` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны предшествовать этому |
| `aszSucc` | `const_char_ptr_const_ptr` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны следовать за этим |
| `nOrder` | `int` | integer, определяющее порядок перед соблюдением aszPre и aszSucc (например, HOOK_MIDDLE) |

```c
APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_optional_hook_add`](../os.lm2#L1879):**

```lm2
os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: APR_OPTIONAL_HOOK

</details>

**Реализация C:** [apr_hooks.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-339)

Источник: [apr_optional_hooks.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-35) · [Адаптер LMX: os.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1864) · [apr_optional_hooks.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-48) · [Адаптер LMX: os.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1864)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_46f0e26ed0b5aefd"></a>
## `apr_optional_hook_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szName` | `const: @char` | - имя function |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )
```

**Результат:** structure хука для данного хука

**Форма вызова [`apr_optional_hook_get`](../os.lm2#L1827):**

```lm2
os\apr_util\optional_hook_get(input_szName)
```

**Реализация C:** [apr_hooks.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=ru#line-324)

Источник: [apr_optional_hooks.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-69) · [Адаптер LMX: os.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1821) · [apr_optional_hooks.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1821)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a8a5d9888e0f0ac"></a>
## `apr_password_validate`

Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `passwd` | `const: @char` | Пароль для подтверждения |
| `hash` | `const: @char` | Пароль для проверки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_password_validate`](../hash.lm2#L91):**

```lm2
hash\apr_util\password_validate(input_passwd input_hash)
```

**Реализация C:** [apr_passwd.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=ru#line-192)

Источник: [apr_md5.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-157) · [Адаптер LMX: hash.lm2:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80) · [apr_md5.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=ru#line-167) · [Адаптер LMX: hash.lm2:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_878aec08cbfda9c7"></a>
## `apr_queue_create`

создать queue FIFO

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_create`](../seq.lm2#L1872):**

```lm2
seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
```

**Реализация C:** [apr_queue.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-101)

Источник: [apr_queue.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-49) · [Адаптер LMX: seq.lm2:1862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1862) · [apr_queue.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-55) · [Адаптер LMX: seq.lm2:1862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1862)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ccd478834ba21042"></a>
## `apr_queue_interrupt_all`

прервать все thread, блокирующиеся в этой queue.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_interrupt_all ( apr_queue_t * queue )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_interrupt_all`](../seq.lm2#L2054):**

```lm2
seq\apr_util\queue_interrupt_all(input_queue)
```

**Реализация C:** [apr_queue.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-362)

Источник: [apr_queue.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-115) · [Адаптер LMX: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2048) · [apr_queue.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-120) · [Адаптер LMX: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2048)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cdbe1f6b87177fbf"></a>
## `apr_queue_pop`

вытащить/получить object из queue, блокируя, если queue уже пуста

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_pop ( apr_queue_t * queue , void * * data )
```

**Результат:** APR_EINTR блокировка была прервана (повторите попытку) APR_EOF, если queue была завершена APR_SUCCESS при успешном извлечении

**Форма вызова [`apr_queue_pop`](../seq.lm2#L1772):**

```lm2
seq\apr_util\queue_pop(input_queue input_data)
```

**Реализация C:** [apr_queue.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-261)

Источник: [apr_queue.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-70) · [Адаптер LMX: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1762) · [apr_queue.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-79) · [Адаптер LMX: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1b945eb1c646749e"></a>
## `apr_queue_push`

отправить/добавить object в queue, блокируя, если queue уже заполнена

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_push ( apr_queue_t * queue , void * data )
```

**Результат:** APR_EINTR блокировка прервана (попробуйте еще раз) APR_EOF queue прекращена APR_SUCCESS при успешной отправке

**Форма вызова [`apr_queue_push`](../seq.lm2#L1748):**

```lm2
seq\apr_util\queue_push(input_queue input_data)
```

**Реализация C:** [apr_queue.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-148)

Источник: [apr_queue.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1738) · [apr_queue.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-68) · [Адаптер LMX: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1738)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abec617f584ee888"></a>
## `apr_queue_size`

возвращает размер queue.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `uint`.

```c
APU_DECLARE ( unsigned int ) apr_queue_size ( apr_queue_t * queue )
```

**Результат:** размер queue

**Форма вызова [`apr_queue_size`](../seq.lm2#L2071):**

```lm2
seq\apr_util\queue_size(input_queue)
```

<a id="worked-capi_abec617f584ee888"></a>
**Пример на LMX · `apr_queue_size`**

Сравним результат `queue_size` с порогом 16, включая саму границу.

```lm2
uint: measured := seq\apr_util\queue_size(queue)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: это не потокобезопасно и предназначено для отчетности/мониторинга queue.

</details>

**Реализация C:** [apr_queue.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-251)

Источник: [apr_queue.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-105) · [Адаптер LMX: seq.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2064) · [apr_queue.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-113) · [Адаптер LMX: seq.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2064)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ac23af31f64b6cf7"></a>
## `apr_queue_term`

завершить queue, отправив прерывание всем блокирующим thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_term ( apr_queue_t * queue )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_queue_term`](../seq.lm2#L2060):**

```lm2
seq\apr_util\queue_term(input_queue)
```

**Реализация C:** [apr_queue.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-379)

Источник: [apr_queue.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-122) · [Адаптер LMX: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2048) · [apr_queue.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-128) · [Адаптер LMX: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2048)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a50a9805998f358"></a>
## `apr_queue_trypop`

вытащить/получить object в queue, немедленно вернувшись, если queue пуста

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypop ( apr_queue_t * queue , void * * data )
```

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue пуста APR_EOF queue завершена APR_SUCCESS при успешном извлечении

**Форма вызова [`apr_queue_trypop`](../seq.lm2#L1781):**

```lm2
seq\apr_util\queue_trypop(input_queue input_data)
```

**Реализация C:** [apr_queue.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-325)

Источник: [apr_queue.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-93) · [Адаптер LMX: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1762) · [apr_queue.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-103) · [Адаптер LMX: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1762)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1db793b2cc6401a6"></a>
## `apr_queue_trypush`

нажать/добавить object в queue, немедленно вернувшись, если queue заполнена

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `queue` | `@apr_queue_t` | queue |
| `data` | `@` | данные |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypush ( apr_queue_t * queue , void * data )
```

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue заполнена APR_EOF queue завершена APR_SUCCESS при успешном нажатии

**Форма вызова [`apr_queue_trypush`](../seq.lm2#L1757):**

```lm2
seq\apr_util\queue_trypush(input_queue input_data)
```

**Реализация C:** [apr_queue.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=ru#line-211)

Источник: [apr_queue.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-81) · [Адаптер LMX: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1738) · [apr_queue.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=ru#line-91) · [Адаптер LMX: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1738)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02111ffbc879e844"></a>
## `apr_redis_add_server`

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `server` | `@apr_redis_server_t` | Сервер для добавления |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_add_server`](../db.lm2#L16724):**

```lm2
db\redis\apr_util\redis_add_server(input_rc input_server)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

</details>

**Реализация C:** [apr_redis.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-143)

Источник: [apr_redis.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-176) · [Адаптер LMX: db.lm2:16716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16716) · [apr_redis.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-184) · [Адаптер LMX: db.lm2:16716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16716)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0e1566f5fa06fc1"></a>
## `apr_redis_create`

Создает новый клиентский object redisd.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_create`](../db.lm2#L16461):**

```lm2
db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
```

**Реализация C:** [apr_redis.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-483)

Источник: [apr_redis.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16449) · [apr_redis.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-246) · [Адаптер LMX: db.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16449)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa565f194e81e59"></a>
## `apr_redis_decr`

Уменьшает значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `@apr_uint32_t` | новое значение после уменьшения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_decr`](../db.lm2#L16557):**

```lm2
db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
```

**Реализация C:** [apr_redis.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1403)

Источник: [apr_redis.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545) · [apr_redis.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58d75b1a88e7f02f"></a>
## `apr_redis_delete`

Удаляет ключ с сервера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_delete`](../db.lm2#L16597):**

```lm2
db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
```

**Реализация C:** [apr_redis.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1030)

Источник: [apr_redis.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-298) · [Адаптер LMX: db.lm2:16587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16587) · [apr_redis.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-304) · [Адаптер LMX: db.lm2:16587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16587)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a3d190135de4c7e"></a>
## `apr_redis_disable_server`

Отключить сервер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `rs` | `@apr_redis_server_t` | Сервер для отключения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_disable_server`](../db.lm2#L16705):**

```lm2
db\redis\apr_util\redis_disable_server(input_rc input_rs)
```

**Реализация C:** [apr_redis.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-297)

Источник: [apr_redis.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-208) · [Адаптер LMX: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697) · [apr_redis.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-213) · [Адаптер LMX: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_adb2913a005881ce"></a>
## `apr_redis_enable_server`

Позволяет снова использовать сервер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `rs` | `@apr_redis_server_t` | Сервер для активации |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_enable_server`](../db.lm2#L16712):**

```lm2
db\redis\apr_util\redis_enable_server(input_rc input_rs)
```

**Реализация C:** [apr_redis.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-285)

Источник: [apr_redis.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-199) · [Адаптер LMX: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697) · [apr_redis.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16697)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6c9ccb4c518c0e89"></a>
## `apr_redis_find_server`

Находит object сервера на основе пары имя хоста/порт.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `host` | `const: @char` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )
```

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова [`apr_redis_find_server`](../db.lm2#L16582):**

```lm2
db\redis\apr_util\redis_find_server(input_rc input_host input_port)
```

**Реализация C:** [apr_redis.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-219)

Источник: [apr_redis.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-188) · [Адаптер LMX: db.lm2:16571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571) · [apr_redis.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:16571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16571)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ea96f1bf90f2e84"></a>
## `apr_redis_find_server_hash`

Выбирает сервер на основе хеша

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `hash` | `const: apr_uint32_t` | Хешированное значение ключа |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )
```

**Результат:** сервер, который контролирует указанный хэш

**Форма вызова [`apr_redis_find_server_hash`](../db.lm2#L16540):**

```lm2
db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
```

<a id="worked-capi_0ea96f1bf90f2e84"></a>
**Пример на LMX · `apr_redis_find_server_hash`**

Сохраним адрес, возвращённый `redis_find_server_hash`, и проверим его перед обращением к данным.

```lm2
@db\redis\apr_util\apr_redis_server_t: address := db\redis\apr_util\redis_find_server_hash(rc hash)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: apr_redis_hash

</details>

**Реализация C:** [apr_redis.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-158)

Источник: [apr_redis.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:16531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531) · [apr_redis.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:16531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a13472fb8435ba91"></a>
## `apr_redis_find_server_hash_default`

выбор сервера, совместимого со стандартным клиентом Perl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `rc` | `@apr_redis_t` | Пул серверов клиента кэша, из которого хеш ключа выбирает сервер. † |
| `hash` | `const: apr_uint32_t` | Хеш ключа кэша для выбора сервера. † |

**Тип результата LMX:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )
```

**Нативный результат:** `apr_redis_server_t *`.

**Форма вызова [`apr_redis_find_server_hash_default`](../db.lm2#L16444):**

```lm2
db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
```

**Реализация C:** [apr_redis.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-169)

Источник: [apr_redis.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-169) · [Адаптер LMX: db.lm2:16433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16433) · [apr_redis.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:16433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f21095fc223f0872"></a>
## `apr_redis_getp`

Получает значение с сервера, распределяя значение из p

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `p` | `@apr_pool_t` | Бассейн для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@@char` | местоположение выделенного значения |
| `len` | `@apr_size_t` | длина данных на эстафете |
| `flags` | `@apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_getp`](../db.lm2#L16675):**

```lm2
db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
```

**Реализация C:** [apr_redis.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-938)

Источник: [apr_redis.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16659) · [apr_redis.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16659)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b24fb25c54aac5c7"></a>
## `apr_redis_hash`

Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | Используемый клиентский object Redis |
| `data` | `const: @char` | Данные, подлежащие хешированию |
| `data_len` | `const: apr_size_t` | Длина данных для использования |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )
```

**Результат:** crc32 хеш данных

**Форма вызова [`apr_redis_hash`](../db.lm2#L16614):**

```lm2
db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
```

**Реализация C:** [apr_redis.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-603)

Источник: [apr_redis.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:16602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16602) · [apr_redis.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:16602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16602)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4505ddcc0ec4daa8"></a>
## `apr_redis_hash_crc32`

Чистый хеш CRC32. Используется некоторыми клиентами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const: @char` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const: apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_redis_hash_crc32`](../db.lm2#L16419):**

```lm2
db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
```

**Реализация C:** [apr_redis.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-579)

Источник: [apr_redis.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408) · [apr_redis.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_960531d96badc468"></a>
## `apr_redis_hash_default`

хэш, совместимый со стандартным клиентом Perl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `baton` | `@` | Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует. † |
| `data` | `const: @char` | Байты ключа кэша для хеш-функции распределения по серверам. † |
| `data_len` | `const: apr_size_t` | Длина или размер данных, на которые ссылается `data`. † |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_redis_hash_default`](../db.lm2#L16428):**

```lm2
db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
```

**Реализация C:** [apr_redis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-593)

Источник: [apr_redis.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-152) · [Адаптер LMX: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408) · [apr_redis.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-155) · [Адаптер LMX: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ef8ec22de442f1ba"></a>
## `apr_redis_incr`

Увеличивает значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, на которое нужно увеличить |
| `new_value` | `@apr_uint32_t` | новое значение после увеличения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_incr`](../db.lm2#L16566):**

```lm2
db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
```

**Реализация C:** [apr_redis.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1397)

Источник: [apr_redis.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545) · [apr_redis.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-335) · [Адаптер LMX: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_38172d803dec10d1"></a>
## `apr_redis_info`

Запросить INFO сервера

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_info`](../db.lm2#L16518):**

```lm2
db\redis\apr_util\redis_info(input_rs input_p input_baton)
```

**Реализация C:** [apr_redis.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1159)

Источник: [apr_redis.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-318) · [Адаптер LMX: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508) · [apr_redis.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6263fa623c9a745"></a>
## `apr_redis_multgetp`

Получает несколько значений с сервера, распределяя значения из p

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_multgetp`](../db.lm2#L16692):**

```lm2
db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
```

**Реализация C:** [apr_redis.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1409)

Источник: [apr_redis.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-358) · [Адаптер LMX: db.lm2:16680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16680) · [apr_redis.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-368) · [Адаптер LMX: db.lm2:16680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16680)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_11ab2d4c063bdbd4"></a>
## `apr_redis_ping`

Пингует сервер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@apr_redis_server_t` | Сервер для проверки связи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_ping`](../db.lm2#L16735):**

```lm2
db\redis\apr_util\redis_ping(input_rs)
```

**Реализация C:** [apr_redis.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1112)

Источник: [apr_redis.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16729) · [apr_redis.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-356) · [Адаптер LMX: db.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16729)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_412f78c8ad3acb3e"></a>
## `apr_redis_server_create`

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для использования |
| `host` | `const: @char` | имя хоста сервера |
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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_server_create`](../db.lm2#L16488):**

```lm2
db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: apr_reslist_create

</details>

**Реализация C:** [apr_redis.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-425)

Источник: [apr_redis.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-216) · [Адаптер LMX: db.lm2:16466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16466) · [apr_redis.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-230) · [Адаптер LMX: db.lm2:16466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_80c8ecce28d0e018"></a>
## `apr_redis_set`

Устанавливает значение по ключу на сервере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const: apr_size_t` | длина данных на эстафете |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_set`](../db.lm2#L16633):**

```lm2
db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
```

**Реализация C:** [apr_redis.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-639)

Источник: [apr_redis.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:16619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16619) · [apr_redis.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-276) · [Адаптер LMX: db.lm2:16619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a2ec092cfb05510"></a>
## `apr_redis_setex`

Устанавливает значение по ключу на сервере

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rc` | `@apr_redis_t` | клиент для использования |
| `key` | `const: @char` | string с нулевым завершением, содержащая ключ |
| `baton` | `@char` | данные для хранения на сервере |
| `data_size` | `const: apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_setex`](../db.lm2#L16654):**

```lm2
db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
```

**Реализация C:** [apr_redis.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-740)

Источник: [apr_redis.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-282) · [Адаптер LMX: db.lm2:16638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16638) · [apr_redis.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-291) · [Адаптер LMX: db.lm2:16638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16638)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_583fa44a8e49f382"></a>
## `apr_redis_stats`

Запросить сервер для получения статистики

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_stats`](../db.lm2#L16503):**

```lm2
db\redis\apr_util\redis_stats(input_rs input_p input_stats)
```

**Реализация C:** [apr_redis.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1520)

Источник: [apr_redis.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-443) · [Адаптер LMX: db.lm2:16493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16493) · [apr_redis.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-449) · [Адаптер LMX: db.lm2:16493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16493)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dba297c8f4325cd"></a>
## `apr_redis_version`

Запросить версию сервера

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_redis_version`](../db.lm2#L16526):**

```lm2
db\redis\apr_util\redis_version(input_rs input_p input_baton)
```

**Реализация C:** [apr_redis.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=ru#line-1221)

Источник: [apr_redis.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-308) · [Адаптер LMX: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508) · [apr_redis.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=ru#line-314) · [Адаптер LMX: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16508)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7721f189dbafa6bc"></a>
## `apr_reslist_acquire`

Извлеките ресурс из списка, при необходимости создав новый. Если мы достигли максимального количества ресурсов, мы заблокируем их до тех пор, пока один из них не станет доступным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@@` | Адрес, по которому будет храниться pointer на ресурс. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_acquire ( apr_reslist_t * reslist , void * * resource )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_acquire`](../seq.lm2#L1843):**

```lm2
seq\apr_util\reslist_acquire(input_reslist input_resource)
```

**Реализация C:** [apr_reslist.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-330)

Источник: [apr_reslist.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-110) · [Адаптер LMX: seq.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1834) · [apr_reslist.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-118) · [Адаптер LMX: seq.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d40a2e59ee3ad70"></a>
## `apr_reslist_acquired_count`

Возвращает количество невыплаченных ресурсов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |

**Тип результата LMX:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_reslist_acquired_count ( apr_reslist_t * reslist )
```

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_reslist_acquired_count`](../seq.lm2#L2102):**

```lm2
seq\apr_util\reslist_acquired_count(input_reslist)
```

**Реализация C:** [apr_reslist.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-439)

Источник: [apr_reslist.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-138) · [Адаптер LMX: seq.lm2:2096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2096) · [apr_reslist.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-142) · [Адаптер LMX: seq.lm2:2096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2096)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c984ed69b916d02"></a>
## `apr_reslist_cleanup_order_set`

Установите порядок очистки списка переписок. Если используется APR_RESLIST_CLEANUP_FIRST, деструкторы будут вызываться перед уничтожением дочерних пулов пула, использованного для создания списка ресурсов. Это позволяет явно уничтожать дочерние пулы внутри деструкторов reslist.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `mode` | `apr_uint32_t` | Режим порядка очистки  APR_RESLIST_CLEANUP_DEFAULT порядок очистки пула по умолчанию APR_RESLIST_CLEANUP_FIRST использовать предварительную очистку пула |

```c
APU_DECLARE ( void ) apr_reslist_cleanup_order_set ( apr_reslist_t * reslist , apr_uint32_t mode )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_reslist_cleanup_order_set`](../seq.lm2#L1808):**

```lm2
seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
```

**Реализация C:** [apr_reslist.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-470)

Источник: [apr_reslist.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-161) · [Адаптер LMX: seq.lm2:1798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1798) · [apr_reslist.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-174) · [Адаптер LMX: seq.lm2:1798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ae5ebb2e4509d7b5"></a>
## `apr_reslist_create`

Создайте новый список ресурсов со следующими parameter: Если APR был скомпилирован без поддержки thread, hmax будет автоматически установлен на 1, а значения min и smax будут принудительно установлены на 1 для любого ненулевого значения.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_create`](../seq.lm2#L1904):**

```lm2
seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
```

**Реализация C:** [apr_reslist.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-255)

Источник: [apr_reslist.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-66) · [Адаптер LMX: seq.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1877) · [apr_reslist.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-89) · [Адаптер LMX: seq.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1877)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d49dd64f5abbecab"></a>
## `apr_reslist_destroy`

Уничтожить данный список ресурсов и все ресурсы, контролируемые этим списком. FIXME: Следует ли блокировать до тех пор, пока не станут доступны все ресурсы, или, может быть, просто уничтожить все свободные, или, может быть, уничтожить их, даже если они могут использоваться чем-то другим? В настоящее время она будет прервана, если есть ресурсы, которые не были освобождены, поэтому предполагается, что все ресурсы были добавлены в список до вызова этой function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Сопротивление, которое нужно уничтожить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_destroy ( apr_reslist_t * reslist )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_destroy`](../seq.lm2#L2085):**

```lm2
seq\apr_util\reslist_destroy(input_reslist)
```

**Реализация C:** [apr_reslist.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-325)

Источник: [apr_reslist.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-97) · [Адаптер LMX: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2076) · [apr_reslist.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-108) · [Адаптер LMX: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2076)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a292ae0fc583572"></a>
## `apr_reslist_invalidate`

Сделайте недействительным ресурс в пуле – например. соединение с базой данных, которое возвращает ошибку "lost connection" и не может быть восстановлено. Используйте это вместо apr_reslist_release, если ресурс плохой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@` | Ресурс, который следует признать недействительным. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_invalidate ( apr_reslist_t * reslist , void * resource )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_invalidate`](../seq.lm2#L1822):**

```lm2
seq\apr_util\reslist_invalidate(input_reslist input_resource)
```

**Реализация C:** [apr_reslist.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-454)

Источник: [apr_reslist.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-144) · [Адаптер LMX: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1813) · [apr_reslist.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-151) · [Адаптер LMX: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_07e13cec6174dec1"></a>
## `apr_reslist_maintain`

Выполните плановое обслуживание списка ресурсов. Этот вызов может создать экземпляр новых ресурсов или истечь срок действия старых ресурсов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_maintain ( apr_reslist_t * reslist )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_maintain`](../seq.lm2#L2092):**

```lm2
seq\apr_util\reslist_maintain(input_reslist)
```

**Реализация C:** [apr_reslist.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-178)

Источник: [apr_reslist.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-154) · [Адаптер LMX: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2076) · [apr_reslist.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-159) · [Адаптер LMX: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2076)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c913bd736cb83e6"></a>
## `apr_reslist_release`

Верните ресурс обратно в список доступных ресурсов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `resource` | `@` | Ресурс для возврата в список. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_release ( apr_reslist_t * reslist , void * resource )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_reslist_release`](../seq.lm2#L1829):**

```lm2
seq\apr_util\reslist_release(input_reslist input_resource)
```

**Реализация C:** [apr_reslist.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-414)

Источник: [apr_reslist.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-121) · [Адаптер LMX: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1813) · [apr_reslist.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-126) · [Адаптер LMX: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5fe60ccf3a413a16"></a>
## `apr_reslist_timeout_set`

Установите timeout, в течение которого сбор будет ждать свободного ресурса при превышении максимального количества ресурсов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reslist` | `@apr_reslist_t` | Список ресурсов. |
| `timeout` | `apr_interval_time_t` | timeout ожидания. Ноль ждет вечно. |

```c
APU_DECLARE ( void ) apr_reslist_timeout_set ( apr_reslist_t * reslist , apr_interval_time_t timeout )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_reslist_timeout_set`](../seq.lm2#L1793):**

```lm2
seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
```

**Реализация C:** [apr_reslist.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=ru#line-433)

Источник: [apr_reslist.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-129) · [Адаптер LMX: seq.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1786) · [apr_reslist.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=ru#line-135) · [Адаптер LMX: seq.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1786)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1c80865e12352976"></a>
## `apr_rmm_addr_get`

Получить физический адрес перемещаемого выделения memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

**Тип результата LMX:** `@`.

```c
APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

**Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

**Форма вызова [`apr_rmm_addr_get`](../os.lm2#L4417):**

```lm2
os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
```

<a id="worked-capi_1c80865e12352976"></a>
**Пример на LMX · `apr_rmm_addr_get`**

Сохраним адрес, возвращённый `rmm_addr_get`, и проверим его перед обращением к данным.

```lm2
@: address := os\memory\apr_util\rmm_addr_get(rmm entity)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [apr_rmm.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-434)

Источник: [apr_rmm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-111) · [Адаптер LMX: os.lm2:4408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4408) · [apr_rmm.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:4408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e3e9a267d77b5f92"></a>
## `apr_rmm_attach`

Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_attach`](../os.lm2#L4502):**

```lm2
os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
```

**Реализация C:** [apr_rmm.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-281)

Источник: [apr_rmm.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:4490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4490) · [apr_rmm.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-73) · [Адаптер LMX: os.lm2:4490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4490)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_550e422b805d0719"></a>
## `apr_rmm_calloc`

Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_calloc`](../os.lm2#L4430):**

```lm2
os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
```

**Реализация C:** [apr_rmm.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-330)

Источник: [apr_rmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422) · [apr_rmm.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eee75ff7cdc2c0b"></a>
## `apr_rmm_destroy`

Уничтожить управляемый блок memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory для уничтожения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_destroy`](../os.lm2#L4513):**

```lm2
os\memory\apr_util\rmm_destroy(input_rmm)
```

<a id="worked-capi_4eee75ff7cdc2c0b"></a>
**Пример на LMX · `apr_rmm_destroy`**

Вызовем `rmm_destroy` один раз и сравним код с ожидаемым для этого случая.

```lm2
os\memory\apr_util\apr_status_t: observed := os\memory\apr_util\rmm_destroy(rmm)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [apr_rmm.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-248)

Источник: [apr_rmm.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-60) · [Адаптер LMX: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507) · [apr_rmm.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-64) · [Адаптер LMX: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_648e56c36331dad3"></a>
## `apr_rmm_detach`

Отсоединиться от управляемого блока memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory, от которого можно отсоединиться. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_detach`](../os.lm2#L4519):**

```lm2
os\memory\apr_util\rmm_detach(input_rmm)
```

**Реализация C:** [apr_rmm.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-301)

Источник: [apr_rmm.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-76) · [Адаптер LMX: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507) · [apr_rmm.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-80) · [Адаптер LMX: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4507)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36ebf50e001f6120"></a>
## `apr_rmm_free`

Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_free`](../os.lm2#L4404):**

```lm2
os\memory\apr_util\rmm_free(input_rmm input_entity)
```

**Реализация C:** [apr_rmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-386)

Источник: [apr_rmm.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-104) · [Адаптер LMX: os.lm2:4396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396) · [apr_rmm.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-109) · [Адаптер LMX: os.lm2:4396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4396)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b15de209146a276e"></a>
## `apr_rmm_init`

Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rmm_init`](../os.lm2#L4485):**

```lm2
os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
```

**Реализация C:** [apr_rmm.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-213)

Источник: [apr_rmm.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-45) · [Адаптер LMX: os.lm2:4470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4470) · [apr_rmm.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-56) · [Адаптер LMX: os.lm2:4470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_79be1dcd7b38e37c"></a>
## `apr_rmm_malloc`

Выделить memory из блока перемещаемой memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_malloc`](../os.lm2#L4437):**

```lm2
os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
```

**Реализация C:** [apr_rmm.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-307)

Источник: [apr_rmm.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422) · [apr_rmm.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-87) · [Адаптер LMX: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4422)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c25aa7678e28dd85"></a>
## `apr_rmm_offset_get`

Вычислить offset перемещаемого выделения memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rmm` | `@apr_rmm_t` | Перемещаемый блок memory |
| `entity` | `@` | Физический адрес для преобразования в offset |

**Тип результата LMX:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )
```

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_offset_get`](../os.lm2#L4450):**

```lm2
os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
```

**Реализация C:** [apr_rmm.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-441)

Источник: [apr_rmm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-119) · [Адаптер LMX: os.lm2:4442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4442) · [apr_rmm.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-124) · [Адаптер LMX: os.lm2:4442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4442)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eba4e2407d9643f6"></a>
## `apr_rmm_overhead_get`

Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Желаемое количество регионов alloc/calloc |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )
```

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_rmm_overhead_get`](../os.lm2#L4391):**

```lm2
os\memory\apr_util\rmm_overhead_get(input_n)
```

**Реализация C:** [apr_rmm.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-451)

Источник: [apr_rmm.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-126) · [Адаптер LMX: os.lm2:4385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4385) · [apr_rmm.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:4385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4385)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0a88c3024ebeec0"></a>
## `apr_rmm_realloc`

Перераспределить memory из блока перемещаемой memory.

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

**Нативный результат:** `apr_rmm_off_t`.

**Форма вызова [`apr_rmm_realloc`](../os.lm2#L4465):**

```lm2
os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
```

**Реализация C:** [apr_rmm.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=ru#line-354)

Источник: [apr_rmm.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-89) · [Адаптер LMX: os.lm2:4455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4455) · [apr_rmm.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=ru#line-95) · [Адаптер LMX: os.lm2:4455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4455)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3631c9a235488a1"></a>
## `apr_sdbm_close`

Закройте файл sdbm, ранее открытый apr_sdbm_open.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных, которую нужно закрыть |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_close`](../db.lm2#L829):**

```lm2
db\apr_util\sdbm_close(input_db)
```

**Реализация C:** [sdbm.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-181)

Источник: [apr_sdbm.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-823) · [apr_sdbm.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-823)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_51e17f8493138e3d"></a>
## `apr_sdbm_delete`

Удаление значения record sdbm по ключу Удаление несуществующей record не является ошибкой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `const: apr_sdbm_datum_t` | Ключевые данные record, которую нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_delete`](../db.lm2#L683):**

```lm2
db\apr_util\sdbm_delete(input_db input_key)
```

**Реализация C:** [sdbm.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-218)

Источник: [apr_sdbm.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-675) · [apr_sdbm.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-675)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_03c75b7017e169b0"></a>
## `apr_sdbm_fetch`

Получить значение record sdbm по ключу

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_fetch`](../db.lm2#L736):**

```lm2
db\apr_util\sdbm_fetch(input_db input_value input_key)
```

**Реализация C:** [sdbm.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-186)

Источник: [apr_sdbm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-726) · [apr_sdbm.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-726)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95d188689366ea65"></a>
## `apr_sdbm_firstkey`

Получить первый ключ record из базы данных. Возвращенные ключи не упорядочены. Чтобы просмотреть список ключей для sdbm, открытого с помощью APR_SHARELOCK, вызывающая сторона должна использовать apr_sdbm_lock до получения первой record и удерживать lock до последнего вызова apr_sdbm_nextkey.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `@apr_sdbm_datum_t` | Ключевые данные первой record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_firstkey`](../db.lm2#L714):**

```lm2
db\apr_util\sdbm_firstkey(input_db input_key)
```

**Реализация C:** [sdbm.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-405)

Источник: [apr_sdbm.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-152) · [Адаптер LMX: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-704) · [apr_sdbm.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-704)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1a689573b3ef2860"></a>
## `apr_sdbm_lock`

lock базы данных sdbm для одновременного выполнения нескольких операций. Вызовы apr_sdbm_lock могут быть вложенными. Все function apr_sdbm выполняют неявную lock. Поскольку lock APR_FLOCK_SHARED нельзя перенести переносимо на lock APR_FLOCK_EXCLUSIVE, вызовы apr_sdbm_store и apr_sdbm_delete завершатся неудачно, если lock APR_FLOCK_SHARED удерживается. Вызов apr_sdbm_lock требует, чтобы база данных была открыта со значением режима APR_SHARELOCK.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для lock |
| `type` | `int` | type замка  APR_FLOCK_SHARED APR_FLOCK_EXCLUSIVE |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_lock`](../db.lm2#L699):**

```lm2
db\apr_util\sdbm_lock(input_db input_type)
```

**Реализация C:** [sdbm_lock.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-25)

Источник: [apr_sdbm.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-688) · [apr_sdbm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-688)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d0f48b2143b074c"></a>
## `apr_sdbm_nextkey`

Получить следующий ключ record из sdbm

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных |
| `key` | `@apr_sdbm_datum_t` | Ключевые данные следующей record |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_nextkey`](../db.lm2#L721):**

```lm2
db\apr_util\sdbm_nextkey(input_db input_key)
```

**Реализация C:** [sdbm.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-427)

Источник: [apr_sdbm.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-163) · [Адаптер LMX: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-704) · [apr_sdbm.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-168) · [Адаптер LMX: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-704)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bb49cc1a685f934"></a>
## `apr_sdbm_open`

Откройте базу данных sdbm по имени файла. Имя sdbm не является настоящим именем файла, поскольку sdbm добавляет суффиксы для отдельных файлов данных и индексных файлов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@@apr_sdbm_t` | Недавно открытая база данных |
| `name` | `const: @char` | Файл sdbm, который нужно открыть |
| `mode` | `apr_int32_t` | Значения flag (flag APR_READ и APR_BINARY являются неявными)  APR_WRITE открыть для доступа read-write APR_CREATE создать sdbm, если он не существует APR_TRUNCATE очистить содержимое sdbm APR_EXCL не удалось для APR_CREATE, если файл существует APR_DELONCLOSE удалить sdbm при закрытии APR_SHARELOCK поддерживает блокировку процесса/машины |
| `perms` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `p` | `@apr_pool_t` | Пул, который будет использоваться при создании sdbm |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_open`](../db.lm2#L808):**

```lm2
db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
```

**Реализация C:** [sdbm.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-171)

Источник: [apr_sdbm.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-790) · [apr_sdbm.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-790)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abf2b51056f12322"></a>
## `apr_sdbm_rdonly`

Возвращает true, если база данных sdbm открыта для доступа read-only.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для тестирования |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )
```

**Нативный результат:** `int`.

**Форма вызова [`apr_sdbm_rdonly`](../db.lm2#L845):**

```lm2
db\apr_util\sdbm_rdonly(input_db)
```

**Реализация C:** [sdbm.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-577)

Источник: [apr_sdbm.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-170) · [Адаптер LMX: db.lm2:839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-839) · [apr_sdbm.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-839)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef53e8a725c1929"></a>
## `apr_sdbm_store`

Сохраните значение record sdbm по ключу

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_store`](../db.lm2#L670):**

```lm2
db\apr_util\sdbm_store(input_db input_key input_value input_opt)
```

**Реализация C:** [sdbm.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-244)

Источник: [apr_sdbm.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-657) · [apr_sdbm.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-657)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a72d9ada74410c64"></a>
## `apr_sdbm_unlock`

Снимите lock sdbm, ранее полученную apr_sdbm_lock.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@apr_sdbm_t` | База данных для разблокировки |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sdbm_unlock`](../db.lm2#L835):**

```lm2
db\apr_util\sdbm_unlock(input_db)
```

**Реализация C:** [sdbm_lock.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-71)

Источник: [apr_sdbm.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-823) · [apr_sdbm.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-823)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2aaf8354e842b63b"></a>
## `apr_sha1_base64`

Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `clear` | `const: @char` | Открытый пароль |
| `len` | `int` | Длина открытого текста пароля |
| `out` | `@char` | Зашифрованный/закодированный пароль |

```c
APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_base64`](../hash.lm2#L123):**

```lm2
hash\apr_util\sha1_base64(input_clear input_len input_out)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Поддержка SHA1 полезна для целей миграции, но она менее безопасна, чем format пароля Apache, поскольку format пароля Apache (MD5) использует случайную соль из восьми символов для генерации одного из многих возможных хэшей для одного и того же пароля.  Netscape использует простой SHA1 без соли, поэтому один и тот же пароль всегда будет генерировать один и тот же хэш, что упрощает взлом, поскольку пространство поиска меньше.

</details>

**Реализация C:** [apr_sha1.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-348)

Источник: [apr_sha1.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-67) · [Адаптер LMX: hash.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-113) · [apr_sha1.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-82) · [Адаптер LMX: hash.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b728ed9a844c0ca4"></a>
## `apr_sha1_final`

Завершить расчет дайджеста SHA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digest` | `@[]uchar` | output buffer, в котором будет храниться дайджест |
| `context` | `@apr_sha1_ctx_t` | context для завершения |

```c
APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_final`](../hash.lm2#L348):**

```lm2
hash\apr_util\sha1_final(input_digest input_context)
```

**Реализация C:** [apr_sha1.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-313)

Источник: [apr_sha1.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-109) · [Адаптер LMX: hash.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-341) · [apr_sha1.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-114) · [Адаптер LMX: hash.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9c1da02650e06b80"></a>
## `apr_sha1_init`

Инициализируйте дайджест SHA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA для инициализации. |

```c
APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_init`](../hash.lm2#L434):**

```lm2
hash\apr_util\sha1_init(input_context)
```

**Реализация C:** [apr_sha1.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-206)

Источник: [apr_sha1.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-84) · [Адаптер LMX: hash.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-429) · [apr_sha1.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-88) · [Адаптер LMX: hash.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-429)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2de77e29514fb87"></a>
## `apr_sha1_update`

Обновите дайджест SHA.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA1 для обновления. |
| `input` | `const: @char` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `uint` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_update`](../hash.lm2#L266):**

```lm2
hash\apr_util\sha1_update(input_context input_input input_inputLen)
```

**Реализация C:** [apr_sha1.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-259)

Источник: [apr_sha1.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-90) · [Адаптер LMX: hash.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-257) · [apr_sha1.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-96) · [Адаптер LMX: hash.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-257)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f73327a5e4540cbf"></a>
## `apr_sha1_update_binary`

Обновите дайджест SHA двоичными данными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | context SHA1 для обновления. |
| `input` | `const: @uchar` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `uint` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_sha1_update_binary`](../hash.lm2#L280):**

```lm2
hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
```

**Реализация C:** [apr_sha1.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=ru#line-220)

Источник: [apr_sha1.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-99) · [Адаптер LMX: hash.lm2:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-271) · [apr_sha1.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=ru#line-105) · [Адаптер LMX: hash.lm2:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f68c5b92d62ea62e"></a>
## `apr_siphash`

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |
| `c` | `uint` | Количество раундов сжатия |
| `d` | `uint` | Количество раундов финализации |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash`](../hash.lm2#L192):**

```lm2
hash\apr_util\siphash(input_src input_len input_key input_c input_d)
```

**Реализация C:** [apr_siphash.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-98)

Источник: [apr_siphash.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-60) · [Адаптер LMX: hash.lm2:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-176) · [apr_siphash.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-70) · [Адаптер LMX: hash.lm2:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8188a964af2c756b"></a>
## `apr_siphash24`

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Сообщение для хеширования |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash24`](../hash.lm2#L161):**

```lm2
hash\apr_util\siphash24(input_src input_len input_key)
```

**Реализация C:** [apr_siphash.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-131)

Источник: [apr_siphash.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-92) · [Адаптер LMX: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149) · [apr_siphash.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-100) · [Адаптер LMX: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f7bcfdebf05b8cca"></a>
## `apr_siphash24_auth`

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@[]uchar` | output buffer (или MAC) |
| `src` | `const: @` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |

```c
APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash24_auth`](../hash.lm2#L367):**

```lm2
hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
```

**Реализация C:** [apr_siphash.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-152)

Источник: [apr_siphash.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-103) · [Адаптер LMX: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353) · [apr_siphash.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-114) · [Адаптер LMX: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a5eeb223edae854"></a>
## `apr_siphash48`

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |

**Тип результата LMX:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash48`](../hash.lm2#L171):**

```lm2
hash\apr_util\siphash48(input_src input_len input_key)
```

**Реализация C:** [apr_siphash.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-161)

Источник: [apr_siphash.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-118) · [Адаптер LMX: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149) · [apr_siphash.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-126) · [Адаптер LMX: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_806be4195b2a6f08"></a>
## `apr_siphash48_auth`

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@[]uchar` | output buffer (или MAC) |
| `src` | `const: @` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |

```c
APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash48_auth`](../hash.lm2#L379):**

```lm2
hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
```

**Реализация C:** [apr_siphash.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-188)

Источник: [apr_siphash.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-129) · [Адаптер LMX: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353) · [apr_siphash.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-140) · [Адаптер LMX: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e9ac09439bcd11b0"></a>
## `apr_siphash_auth`

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@[]uchar` | output buffer (или MAC) |
| `src` | `const: @` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const: @[]uchar` | secret key |
| `c` | `uint` | Количество раундов сжатия |
| `d` | `uint` | Количество раундов финализации |

```c
APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова [`apr_siphash_auth`](../hash.lm2#L402):**

```lm2
hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
```

**Реализация C:** [apr_siphash.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=ru#line-121)

Источник: [apr_siphash.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-74) · [Адаптер LMX: hash.lm2:384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-384) · [apr_siphash.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=ru#line-87) · [Адаптер LMX: hash.lm2:384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-384)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_43bcca599d1a80e1"></a>
## `apr_strmatch`

Поиск предварительно скомпилированного шаблона в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const: @apr_strmatch_pattern` | Узор |
| `s` | `const: @char` | string, в которой нужно искать шаблон |
| `slen` | `apr_size_t` | Длина s (исключая нулевой терминатор) |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )
```

**Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

**Форма вызова [`apr_strmatch`](../text.lm2#L9018):**

```lm2
text\search\apr_util\strmatch(input_pattern input_s input_slen)
```

<a id="worked-capi_43bcca599d1a80e1"></a>
**Пример на LMX · `apr_strmatch`**

Сохраним адрес, возвращённый `strmatch`, и проверим его перед обращением к данным.

```lm2
const: @char: address := text\search\apr_util\strmatch(pattern s slen)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

Источник: [apr_strmatch.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:9007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9007) · [apr_strmatch.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:9007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9007)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e7359a2f60634b1"></a>
## `apr_strmatch_precompile`

Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить шаблон |
| `s` | `const: @char` | string шаблона |
| `case_sensitive` | `int` | Должно ли сопоставление быть чувствительным к регистру |

**Тип результата LMX:** `const: @apr_strmatch_pattern`.

```c
APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )
```

**Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

**Форма вызова [`apr_strmatch_precompile`](../text.lm2#L9002):**

```lm2
text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
```

<a id="worked-capi_3e7359a2f60634b1"></a>
**Пример на LMX · `apr_strmatch_precompile`**

Сохраним адрес, возвращённый `strmatch_precompile`, и проверим его перед обращением к данным.

```lm2
const: @text\search\apr_util\apr_strmatch_pattern: address := text\search\apr_util\strmatch_precompile(p s case_sensitive)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [apr_strmatch.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=ru#line-82)

Источник: [apr_strmatch.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-67) · [Адаптер LMX: text.lm2:8991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8991) · [apr_strmatch.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=ru#line-74) · [Адаптер LMX: text.lm2:8991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_19c7d87691b5cabe"></a>
## `apr_text_append`

Добавить фрагмент текста в конец списка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `hdr` | `@apr_text_header` | Текстовый заголовок, к которому нужно добавить |
| `text` | `const: @char` | Новый текст для добавления |

```c
APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_text_append`](../document.lm2#L107156):**

```lm2
document\xml\apr_util\text_append(input_p input_hdr input_text)
```

**Реализация C:** [apr_xml.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-572)

Источник: [apr_xml.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:107147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107147) · [apr_xml.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:107147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107147)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_204596c318ad5316"></a>
## `apr_thread_pool_busy_count`

Получить текущее количество занятых thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )
```

**Результат:** Количество занятых thread

**Форма вызова [`apr_thread_pool_busy_count`](../os.lm2#L10503):**

```lm2
os\thread\apr_util\thread_pool_busy_count(input_me)
```

<a id="worked-capi_204596c318ad5316"></a>
**Пример на LMX · `apr_thread_pool_busy_count`**

Соберём входные данные для `thread_pool_busy_count` в одном описании метода.

```lm2
ReadThreadPoolBusyCount:
    @os\thread\apr_util\apr_thread_pool_t: me
    return: os\thread\apr_util\apr_size_t
    run:
        return: os\thread\apr_util\thread_pool_busy_count(me)
```

При вызове `run` получим значение типа `apr_size_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [apr_thread_pool.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-821)

Источник: [apr_thread_pool.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-165) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-170) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bfd9d89b0197d32c"></a>
## `apr_thread_pool_create`

Создать thread pool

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

**Результат:** APR_SUCCESS, если thread pool был создан успешно. В противном случае error code.

**Форма вызова [`apr_thread_pool_create`](../os.lm2#L10482):**

```lm2
os\thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
```

**Реализация C:** [apr_thread_pool.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-413)

Источник: [apr_thread_pool.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-66) · [Адаптер LMX: os.lm2:10467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10467) · [apr_thread_pool.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-77) · [Адаптер LMX: os.lm2:10467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10467)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_88df12da0f7d12c4"></a>
## `apr_thread_pool_destroy`

Уничтожить thread pool и остановить все thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | Пул потоков с рабочими потоками и ожидающими задачами для завершения. † |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )
```

**Результат:** APR_SUCCESS, если все thread остановлены.

**Форма вызова [`apr_thread_pool_destroy`](../os.lm2#L10583):**

```lm2
os\thread\apr_util\thread_pool_destroy(input_me)
```

**Реализация C:** [apr_thread_pool.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-453)

Источник: [apr_thread_pool.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10576) · [apr_thread_pool.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-86) · [Адаптер LMX: os.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10576)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fdc8f58edf28c2f"></a>
## `apr_thread_pool_idle_count`

Получить текущее количество простаивающих thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )
```

**Результат:** Количество простаивающих thread

**Форма вызова [`apr_thread_pool_idle_count`](../os.lm2#L10510):**

```lm2
os\thread\apr_util\thread_pool_idle_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-826)

Источник: [apr_thread_pool.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-172) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-177) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c0124367dbcfa6ba"></a>
## `apr_thread_pool_idle_max_get`

function доступа для максимального количества простаивающих thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )
```

**Результат:** Текущее максимальное количество

**Форма вызова [`apr_thread_pool_idle_max_get`](../os.lm2#L10517):**

```lm2
os\thread\apr_util\thread_pool_idle_max_get(input_me)
```

**Реализация C:** [apr_thread_pool.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-856)

Источник: [apr_thread_pool.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-221) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-226) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7dbe38e14bd04a33"></a>
## `apr_thread_pool_idle_max_set`

function доступа для максимального количества простаивающих thread. Количество текущих простаивающих thread будет уменьшено до нового предела.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `cnt` | `apr_size_t` | Число |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

**Результат:** Количество остановленных thread.

**Форма вызова [`apr_thread_pool_idle_max_set`](../os.lm2#L10361):**

```lm2
os\thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
```

**Реализация C:** [apr_thread_pool.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-930)

Источник: [apr_thread_pool.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-179) · [Адаптер LMX: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10351) · [apr_thread_pool.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-186) · [Адаптер LMX: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10351)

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

**Форма вызова [`apr_thread_pool_idle_wait_get`](../os.lm2#L10492):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_get(input_me)
```

**Реализация C:** [apr_thread_pool.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-862)

Источник: [apr_thread_pool.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-258) · [Адаптер LMX: os.lm2:10487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10487) · [apr_thread_pool.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:10487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10487)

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

**Форма вызова [`apr_thread_pool_idle_wait_set`](../os.lm2#L10346):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
```

**Реализация C:** [apr_thread_pool.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-938)

Источник: [apr_thread_pool.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-248) · [Адаптер LMX: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10339) · [apr_thread_pool.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10339) · [apr_thread_pool.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-243) · [Адаптер LMX: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10339)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d53e43e5987cda07"></a>
## `apr_thread_pool_push`

Запланируйте задачу ниже задач с тем же приоритетом.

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

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_push`](../os.lm2#L10402):**

```lm2
os\thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
```

**Реализация C:** [apr_thread_pool.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-671)

Источник: [apr_thread_pool.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-88) · [Адаптер LMX: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10387) · [apr_thread_pool.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10387)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b8f8bbae54ccd615"></a>
## `apr_thread_pool_schedule`

Запланируйте запуск задачи после задержки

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

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_schedule`](../os.lm2#L10433):**

```lm2
os\thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
```

**Реализация C:** [apr_thread_pool.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-680)

Источник: [apr_thread_pool.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-102) · [Адаптер LMX: os.lm2:10418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10418) · [apr_thread_pool.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-111) · [Адаптер LMX: os.lm2:10418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10418)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_509f92dc1b8e975e"></a>
## `apr_thread_pool_scheduled_tasks_count`

Получить текущее количество запланированных задач, ожидающих в queue.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )
```

**Результат:** Количество запланированных задач в queue

**Форма вызова [`apr_thread_pool_scheduled_tasks_count`](../os.lm2#L10524):**

```lm2
os\thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-811)

Источник: [apr_thread_pool.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-151) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5cefbb7a8cf8eed5"></a>
## `apr_thread_pool_task_owner_get`

Получить владельца задачи, которая в данный момент выполняется thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thd` | `@apr_thread_t` | thread выполняет задачу |
| `owner` | `@@` | pointer на получение владельца задачи. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )
```

**Результат:** APR_SUCCESS, если владелец найден успешно

**Форма вызова [`apr_thread_pool_task_owner_get`](../os.lm2#L10462):**

```lm2
os\thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
```

**Реализация C:** [apr_thread_pool.c:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-995)

Источник: [apr_thread_pool.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-283) · [Адаптер LMX: os.lm2:10453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10453) · [apr_thread_pool.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-289) · [Адаптер LMX: os.lm2:10453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10453)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35a5859698f17857"></a>
## `apr_thread_pool_tasks_cancel`

Отменить задачи, отправленные владельцем. Если в данный момент выполняется какая-либо задача от владельца, function будет вращаться до тех пор, пока задача не завершится.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `owner` | `@` | Владелец задачи |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )
```

**Результат:** APR_SUCCESS, если задача была успешно отменена

**Форма вызова [`apr_thread_pool_tasks_cancel`](../os.lm2#L10448):**

```lm2
os\thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. function задачи не должна вызывать отмену, иначе function может зависнуть навсегда. function утверждает, если обнаруживает такой случай.

</details>

**Реализация C:** [apr_thread_pool.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-784)

Источник: [apr_thread_pool.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-132) · [Адаптер LMX: os.lm2:10438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10438) · [apr_thread_pool.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-141) · [Адаптер LMX: os.lm2:10438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10438)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2c3ffecdf6cda05"></a>
## `apr_thread_pool_tasks_count`

Получить текущее количество задач, ожидающих в queue

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )
```

**Результат:** Количество задач в queue

**Форма вызова [`apr_thread_pool_tasks_count`](../os.lm2#L10531):**

```lm2
os\thread\apr_util\thread_pool_tasks_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-805)

Источник: [apr_thread_pool.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-144) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-149) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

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

**Форма вызова [`apr_thread_pool_tasks_high_count`](../os.lm2#L10536):**

```lm2
os\thread\apr_util\thread_pool_tasks_high_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-838)

Источник: [apr_thread_pool.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-203) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-199) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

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

**Форма вызова [`apr_thread_pool_tasks_run_count`](../os.lm2#L10541):**

```lm2
os\thread\apr_util\thread_pool_tasks_run_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-832)

Источник: [apr_thread_pool.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-195) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-191) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e23172f7a633e45b"></a>
## `apr_thread_pool_thread_max_get`

function доступа для максимального количества thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )
```

**Результат:** Текущее максимальное количество

**Форма вызова [`apr_thread_pool_thread_max_get`](../os.lm2#L10548):**

```lm2
os\thread\apr_util\thread_pool_thread_max_get(input_me)
```

**Реализация C:** [apr_thread_pool.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-949)

Источник: [apr_thread_pool.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-260) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-265) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d3832a4be273cb2"></a>
## `apr_thread_pool_thread_max_set`

function доступа для максимального количества thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `cnt` | `apr_size_t` | Количество thread |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

**Результат:** Исходное максимальное количество thread

**Форма вызова [`apr_thread_pool_thread_max_set`](../os.lm2#L10369):**

```lm2
os\thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
```

**Реализация C:** [apr_thread_pool.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-958)

Источник: [apr_thread_pool.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-228) · [Адаптер LMX: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10351) · [apr_thread_pool.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-234) · [Адаптер LMX: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10351)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d8f0aadb4c652ec3"></a>
## `apr_thread_pool_threads_count`

Получить текущее количество thread

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )
```

**Результат:** Общее количество thread

**Форма вызова [`apr_thread_pool_threads_count`](../os.lm2#L10555):**

```lm2
os\thread\apr_util\thread_pool_threads_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-816)

Источник: [apr_thread_pool.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-158) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-163) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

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

**Форма вызова [`apr_thread_pool_threads_high_count`](../os.lm2#L10560):**

```lm2
os\thread\apr_util\thread_pool_threads_high_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-844)

Источник: [apr_thread_pool.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-207) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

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

**Форма вызова [`apr_thread_pool_threads_idle_timeout_count`](../os.lm2#L10565):**

```lm2
os\thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
```

**Реализация C:** [apr_thread_pool.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-850)

Источник: [apr_thread_pool.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-219) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-215) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63c46f447c13c4e3"></a>
## `apr_thread_pool_threshold_get`

function доступа к порогу задач в queue для запуска нового thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )
```

**Результат:** Текущий порог

**Форма вызова [`apr_thread_pool_threshold_get`](../os.lm2#L10572):**

```lm2
os\thread\apr_util\thread_pool_threshold_get(input_me)
```

**Реализация C:** [apr_thread_pool.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-980)

Источник: [apr_thread_pool.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-276) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496) · [apr_thread_pool.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-281) · [Адаптер LMX: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10496)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0b4b73150f470152"></a>
## `apr_thread_pool_threshold_set`

function доступа к порогу задач в queue для запуска нового thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `me` | `@apr_thread_pool_t` | thread pool |
| `val` | `apr_size_t` | Порог числа ожидающих задач, выше которого пул может создать дополнительный рабочий поток. † |

**Тип результата LMX:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )
```

**Результат:** Исходный порог

**Форма вызова [`apr_thread_pool_threshold_set`](../os.lm2#L10382):**

```lm2
os\thread\apr_util\thread_pool_threshold_set(input_me input_val)
```

**Реализация C:** [apr_thread_pool.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-985)

Источник: [apr_thread_pool.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-267) · [Адаптер LMX: os.lm2:10373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10373) · [apr_thread_pool.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-273) · [Адаптер LMX: os.lm2:10373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10373)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9af599ef291c5f7b"></a>
## `apr_thread_pool_top`

Поставьте задачу выше задач с одинаковым приоритетом.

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

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова [`apr_thread_pool_top`](../os.lm2#L10413):**

```lm2
os\thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
```

**Реализация C:** [apr_thread_pool.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=ru#line-689)

Источник: [apr_thread_pool.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10387) · [apr_thread_pool.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=ru#line-126) · [Адаптер LMX: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-10387)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e5d83a8f4dbb99d"></a>
## `apr_uri_parse`

Разберите заданный URI, заполните все предоставленные field structure apr_uri_t. Это устраняет необходимость многократного извлечения информации о хосте, порте, пути и запросе в модулях.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `uri` | `const: @char` | URI для анализа |
| `uptr` | `@apr_uri_t` | apr_uri_t для заполнения. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )
```

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова [`apr_uri_parse`](../net.lm2#L1065):**

```lm2
net\apr_util\uri_parse(input_p input_uri input_uptr)
```

**Реализация C:** [apr_uri.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-722)

Источник: [apr_uri.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1053) · [apr_uri.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-159) · [Адаптер LMX: net.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1053)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="scenario-more_systems_apu_uri_components"></a>
**Собрать публичный URL из разобранных частей**

Разберём URL с именем пользователя, портом и строкой запроса. apr_uri_unparse позволяет выбрать, какие части включать в новую строку.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/platform_extra_apr_util.lm2"

MoreSystemsApuUriComponents:
    return: int
    run:
        Standard\assert(os\apr\initialize() = AprUtilNative\APR_SUCCESS())
        @os\memory\apr\apr_pool_t: pool := 0
        Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprUtilNative\APR_SUCCESS())
        net\apr_util\apr_uri_t: parts
        Standard\assert(net\apr_util\uri_parse(pool "https://user@example.test:8443/a?x=1" @parts) = AprUtilNative\APR_SUCCESS())
        Standard\assert(Standard\strcmp(parts\hostname "example.test") = 0 && parts\port = 8443)
        Standard\assert(Standard\strcmp(parts\path "/a") = 0 && Standard\strcmp(parts\query "x=1") = 0)
        @char: publicUrl := net\apr_util\uri_unparse(pool @parts AprUtilNative\APR_URI_UNP_OMITUSERINFO() | AprUtilNative\APR_URI_UNP_OMITQUERY())
        Standard\assert(publicUrl != 0 && Standard\strcmp(publicUrl "https://example.test:8443/a") = 0)
        os\memory\apr\pool_destroy(pool)
        os\apr\terminate()
        Standard\puts("public URL = https://example.test:8443/a")
        return: 0
```

Новая строка https://example.test:8443/a сохраняет узел, порт и путь, а данные пользователя и запрос опускаются. Все строки живут до уничтожения пула.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_91c7f4fd77a10eaf"></a>
## `apr_uri_parse_hostinfo`

Особый случай для анализа CONNECT: он поставляется только с частью информации о хосте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `hostinfo` | `const: @char` | string Hostinfo для анализа |
| `uptr` | `@apr_uri_t` | apr_uri_t для заполнения. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )
```

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова [`apr_uri_parse_hostinfo`](../net.lm2#L1049):**

```lm2
net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
```

**Реализация C:** [apr_uri.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-916)

Источник: [apr_uri.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-162) · [Адаптер LMX: net.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1038) · [apr_uri.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-169) · [Адаптер LMX: net.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1038)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_83d297b6a90ebddd"></a>
## `apr_uri_port_of_scheme`

Возвращает порт по умолчанию для данной схемы. Распознаваемые схемы: http, ftp, https, gopher, wais, nntp, snews и prospero.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `scheme_str` | `const: @char` | string, содержащая текущую схему |

**Тип результата LMX:** `apr_port_t`.

```c
APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )
```

**Результат:** Порт по умолчанию для этой схемы

**Форма вызова [`apr_uri_port_of_scheme`](../net.lm2#L1033):**

```lm2
net\apr_util\uri_port_of_scheme(input_scheme_str)
```

<a id="worked-capi_83d297b6a90ebddd"></a>
**Пример на LMX · `apr_uri_port_of_scheme`**

Соберём входные данные для `uri_port_of_scheme` в одном описании метода.

```lm2
ReadUriPortOfScheme:
    const: @char: scheme_str
    return: net\apr_util\apr_port_t
    run:
        return: net\apr_util\uri_port_of_scheme(scheme_str)
```

При вызове `run` получим значение типа `apr_port_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [apr_uri.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-73)

Источник: [apr_uri.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-121) · [Адаптер LMX: net.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1025) · [apr_uri.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-127) · [Адаптер LMX: net.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_264d6a2fe0d67480"></a>
## `apr_uri_unparse`

Разобрать structure apr_uri_t на string URI. При необходимости отключите пароль из соображений безопасности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `uptr` | `const: @apr_uri_t` | Все части uri |
| `flags` | `uint` | Как разобрать uri.  Один из:  APR_URI_UNP_OMITSITEPART Подавить "scheme://user\@site:port" APR_URI_UNP_OMITUSER            Просто пропустить пользователя APR_URI_UNP_OMITPASSWORD Просто пропустить пароль APR_URI_UNP_OMITUSERINFO Пропустить часть "user:password\@" APR_URI_UNP_REVEALPASSWORD Показать простой текстовый пароль (по умолчанию: показать XXXXXXXX) APR_URI_UNP_OMITPATHINFO        Показать только "scheme://user\@site:port" APR_URI_UNP_OMITQUERY Опустить "?queryarg" или "#fragment". |

**Тип результата LMX:** `@char`.

```c
APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )
```

**Результат:** URI как string

**Форма вызова [`apr_uri_unparse`](../net.lm2#L1085):**

```lm2
net\apr_util\uri_unparse(input_p input_uptr input_flags)
```

**Реализация C:** [apr_uri.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-90)

Источник: [apr_uri.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-129) · [Адаптер LMX: net.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1070) · [apr_uri.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=ru#line-146) · [Адаптер LMX: net.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-1070)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbe994e41d96a8ff"></a>
## `apr_uuid_format`

Отформатируйте UUID в string, следуя стандартному format.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@char` | buffer, в который помещается отформатированная string UUID. Его длина должна быть не менее APR_UUID_FORMATTED_LENGTH + 1 bytes, чтобы содержать отформатированный UUID и нулевой терминатор. |
| `uuid` | `const: @apr_uuid_t` | UUID для форматирования. |

```c
APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_uuid_format`](../random.lm2#L251):**

```lm2
random\apr_util\uuid_format(input_buffer input_uuid)
```

**Реализация C:** [uuid.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-25)

Источник: [apr_uuid.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-55) · [Адаптер LMX: random.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-243) · [apr_uuid.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-62) · [Адаптер LMX: random.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-243)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c7ce6e046291dd"></a>
## `apr_uuid_get`

Создайте и верните (новый) UUID.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uuid` | `@apr_uuid_t` | Полученный UUID |

```c
APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_uuid_get`](../random.lm2#L261):**

```lm2
random\apr_util\uuid_get(input_uuid)
```

**Реализация C:** [getuuid.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=ru#line-175)

Источник: [apr_uuid.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-49) · [Адаптер LMX: random.lm2:256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-256) · [apr_uuid.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-53) · [Адаптер LMX: random.lm2:256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b97f96923644e7"></a>
## `apr_uuid_parse`

Разобрать string стандартного format в UUID.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uuid` | `@apr_uuid_t` | Полученный UUID |
| `uuid_str` | `const: @char` | Отформатированный UUID |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uuid_parse`](../random.lm2#L238):**

```lm2
random\apr_util\uuid_parse(input_uuid input_uuid_str)
```

**Реализация C:** [uuid.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=ru#line-94)

Источник: [apr_uuid.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-64) · [Адаптер LMX: random.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-230) · [apr_uuid.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=ru#line-69) · [Адаптер LMX: random.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-230)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9754210f03d3130e"></a>
## `apr_xlate_close`

Закройте handle перевода кодовой страницы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle перевода кодовой страницы, который нужно закрыть |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_close`](../text.lm2#L9689):**

```lm2
text\unicode\apr_util\xlate_close(input_convset)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

</details>

**Реализация C — варианты исходников:** [xlate.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-420) · [xlate.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-455)

Источник: [apr_xlate.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-149) · [Адаптер LMX: text.lm2:9683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9683) · [apr_xlate.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-156) · [Адаптер LMX: text.lm2:9683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9683)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_da7b3914d672e787"></a>
## `apr_xlate_conv_buffer`

Преобразование buffer текста из одной кодовой страницы в другую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inbuf` | `const: @char` | Адрес исходного buffer |
| `inbytes_left` | `@apr_size_t` | Ввод: количество входных данных для перевода. Выход: количество входных данных, которые еще не переведены. |
| `outbuf` | `@char` | Адрес buffer назначения |
| `outbytes_left` | `@apr_size_t` | Входные данные: размер output buffer. Вывод: объем output buffer, который еще не использован. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_conv_buffer`](../text.lm2#L9635):**

```lm2
text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).
Возвращает APR_INCOMPLETE, если input buffer заканчивается неполным многобайтовым символом.

Чтобы правильно завершить output buffer для некоторых кодировок многобайтового набора символов, необходимо выполнить окончательный вызов этой function после преобразования всей входной string, передав parameter inbuf и inbytes_left как NULL.  (Обратите внимание, что этот режим работает только начиная с версии 1.1.0 onward)

</details>

**Реализация C — варианты исходников:** [xlate.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-283) · [xlate.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-446)

Источник: [apr_xlate.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-95) · [Адаптер LMX: text.lm2:9619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9619) · [apr_xlate.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-117) · [Адаптер LMX: text.lm2:9619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b72ba506e5089df"></a>
## `apr_xlate_conv_byte`

Преобразование однобайтового символа из одной кодировки в другую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inchar` | `uchar` | Однобайтовый символ для преобразования. |

**Тип результата LMX:** `apr_int32_t`.

```c
APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )
```

**Нативный результат:** `apr_int32_t`.

**Форма вызова [`apr_xlate_conv_byte`](../text.lm2#L9661):**

```lm2
text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: это работает только при преобразовании однобайтовых наборов символов.
-1 будет возвращен, если преобразование невозможно выполнить.

</details>

**Реализация C — варианты исходников:** [xlate.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-409) · [xlate.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-440)

Источник: [apr_xlate.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-138) · [Адаптер LMX: text.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9653) · [apr_xlate.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-146) · [Адаптер LMX: text.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9653)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9932eefd88a9c5ec"></a>
## `apr_xlate_conv_char`

Целью apr_xlate_conv_char является перевод одного символа за раз. Это необходимо написать осторожно, чтобы оно работало с наборами символов double-byte.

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

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_conv_char`](../text.lm2#L9614):**

```lm2
text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
```

Источник: [apr_xlate.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-125) · [Адаптер LMX: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9603) · [apr_xlate.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-134) · [Адаптер LMX: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9603)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3adafe90012d66e6"></a>
## `apr_xlate_open`

Настройте преобразование текста из одной кодировки в другую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@@apr_xlate_t` | handle, который будет заполнен этой function |
| `topage` | `const: @char` | Имя целевой кодировки |
| `frompage` | `const: @char` | Имя исходной кодировки |
| `pool` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_open`](../text.lm2#L9678):**

```lm2
text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Укажите APR_DEFAULT_CHARSET для одного из имен кодировки, чтобы указать кодировку исходного кода во время компиляции.  Это полезно, если в исходном коде есть литеральные string, которые необходимо перевести в соответствии с кодировкой исходного кода.
APR_DEFAULT_CHARSET бесполезен, если исходный код вызывающего объекта не был закодирован в той же кодировке, что и APR во время компиляции.

Укажите APR_LOCALE_CHARSET для одного из имен кодировки, чтобы указать кодировку текущей локали.

Возвращайте APR_EINVAL, если не удается получить конверт, или APR_ENOTIMPL, если перекодирование кодировки вообще недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

</details>

**Реализация C — варианты исходников:** [xlate.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-198) · [xlate.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-427)

Источник: [apr_xlate.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-41) · [Адаптер LMX: text.lm2:9666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9666) · [apr_xlate.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:9666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9666)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_26558b64b2b7c8b6"></a>
## `apr_xlate_sb_get`

Узнайте, является ли указанное преобразование однобайтовым.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `convset` | `@apr_xlate_t` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `onoff` | `@int` | Вывод: является ли преобразование однобайтовым или нет. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_xlate_sb_get`](../text.lm2#L9648):**

```lm2
text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

</details>

**Реализация C — варианты исходников:** [xlate.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-277) · [xlate.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-435)

Источник: [apr_xlate.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-84) · [Адаптер LMX: text.lm2:9640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9640) · [apr_xlate.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-93) · [Адаптер LMX: text.lm2:9640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9640)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e46d889bb6962659"></a>
## `apr_xml_empty_elem`

пустой элемент XML

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `const: @apr_xml_elem` | Элемент XML необходимо очистить. |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )
```

**Результат:** string, которая хранилась в элементе XML

**Форма вызова [`apr_xml_empty_elem`](../document.lm2#L107198):**

```lm2
document\xml\apr_util\xml_empty_elem(input_p input_elem)
```

**Реализация C:** [apr_xml.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-976)

Источник: [apr_xml.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:107189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107189) · [apr_xml.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:107189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6d7106be78076d98"></a>
## `apr_xml_insert_uri`

верните index URI (существующий) или вставьте его и верните новый index

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri_array` | `@apr_array_header_t` | array для вставки |
| `uri` | `const: @char` | URI для вставки |

**Тип результата LMX:** `int`.

```c
APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )
```

**Результат:** int index uri

**Форма вызова [`apr_xml_insert_uri`](../document.lm2#L107126):**

```lm2
document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
```

**Реализация C:** [apr_xml.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-991)

Источник: [apr_xml.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:107117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107117) · [apr_xml.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:107117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36e7bcad6e0d9fe8"></a>
## `apr_xml_parse_file`

Разобрать файл, создав xml_doc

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

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова [`apr_xml_parse_file`](../document.lm2#L107243):**

```lm2
document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
```

**Реализация C:** [apr_xml.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-534)

Источник: [apr_xml.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:107227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107227) · [apr_xml.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:107227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107227)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6e55c2f95b75803"></a>
## `apr_xml_parser_convert_doc`

Преобразовать разобранное дерево в EBCDIC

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

**Результат:** Любые ошибки, обнаруженные при конвертации.

**Форма вызова [`apr_xml_parser_convert_doc`](../document.lm2#L107172):**

```lm2
document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
```

**Реализация C:** [apr_xml.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-1067)

Источник: [apr_xml.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:107161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107161) · [apr_xml.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:107161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3692513054f2805c"></a>
## `apr_xml_parser_create`

Создайте parser XML.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для размещения parser и результатов синтаксического анализа. |

**Тип результата LMX:** `@apr_xml_parser`.

```c
APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )
```

**Результат:** Новый parser.

**Форма вызова [`apr_xml_parser_create`](../document.lm2#L107302):**

```lm2
document\xml\apr_util\xml_parser_create(input_pool)
```

**Реализация C:** [apr_xml.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-403)

Источник: [apr_xml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:107295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107295) · [apr_xml.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:107295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107295)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3281e187ff1818ce"></a>
## `apr_xml_parser_done`

Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@apr_xml_parser` | parser XML для анализа этих данных. |
| `pdoc` | `@@apr_xml_doc` | Полученная информация анализа. Может быть NULL, чтобы просто прекратить анализ без получения информации. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )
```

**Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

**Форма вызова [`apr_xml_parser_done`](../document.lm2#L107290):**

```lm2
document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
```

**Реализация C:** [apr_xml.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-471)

Источник: [apr_xml.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:107280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107280) · [apr_xml.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:107280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_df4075d3db8503a9"></a>
## `apr_xml_parser_feed`

Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@apr_xml_parser` | parser XML для анализа этих данных. |
| `data` | `const: @char` | Данные для анализа. |
| `len` | `apr_size_t` | Длина данных. |

**Тип результата LMX:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )
```

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова [`apr_xml_parser_feed`](../document.lm2#L107259):**

```lm2
document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
```

**Реализация C:** [apr_xml.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-464)

Источник: [apr_xml.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:107248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107248) · [apr_xml.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:107248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107248)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d2bcfb720127f5a8"></a>
## `apr_xml_parser_geterror`

Получите дополнительную информацию об ошибке от анализатора.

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

**Результат:** buffer ошибок

**Форма вызова [`apr_xml_parser_geterror`](../document.lm2#L107275):**

```lm2
document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
```

**Реализация C:** [apr_xml.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-487)

Источник: [apr_xml.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:107264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107264) · [apr_xml.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:107264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c30dc69229a2cc40"></a>
## `apr_xml_quote_elem`

Цитировать элемент XML

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `@apr_xml_elem` | Элемент для цитирования |

```c
APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_xml_quote_elem`](../document.lm2#L107184):**

```lm2
document\xml\apr_util\xml_quote_elem(input_p input_elem)
```

**Реализация C:** [apr_xml.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-925)

Источник: [apr_xml.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:107177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107177) · [apr_xml.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:107177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107177)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_029c5d43f01e7863"></a>
## `apr_xml_quote_string`

цитата string XML. Замените '\<', '\>', and '\&' на '\<', '\>',  и '\&'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `s` | `const: @char` | string для цитирования |
| `quotes` | `int` | Если кавычки верны, замените '"' на '\"'. |

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )
```

**Результат:** string в кавычках

**Форма вызова [`apr_xml_quote_string`](../document.lm2#L107142):**

```lm2
document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Если string не содержит специальных символов, она не дублируется в пул и возвращается исходная string.

</details>

**Реализация C:** [apr_xml.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-606)

Источник: [apr_xml.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-307) · [Адаптер LMX: document.lm2:107131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107131) · [apr_xml.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:107131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107131)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c835d7d0cd1f2cf"></a>
## `apr_xml_to_text`

Преобразует дерево элементов XML в плоский текст.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `elem` | `const: @apr_xml_elem` | Элемент XML для преобразования |
| `style` | `int` | Как замаскировать XML.  Один из:  APR_XML_X2T_FULL начальный тег, содержимое, конечный тег APR_XML_X2T_INNER только содержимое APR_XML_X2T_LANG_INNER xml:lang + внутреннее содержимое APR_XML_X2T_FULL_NS_LANG        FULL + ns defns + xml:lang APR_XML_X2T_PARSED исходные префиксы |
| `namespaces` | `@apr_array_header_t` | namespace текущего элемента XML. |
| `ns_map` | `@int` | Сопоставление namespace |
| `pbuf` | `const: @@char` | buffer для помещения преобразованного текста в |
| `psize` | `@apr_size_t` | Размер преобразованного текста |

```c
APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )
```

**Нативный результат:** `void`.

**Форма вызова [`apr_xml_to_text`](../document.lm2#L107222):**

```lm2
document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
```

**Реализация C:** [apr_xml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=ru#line-959)

Источник: [apr_xml.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:107203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107203) · [apr_xml.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:107203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-107203)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: XML](https://ru.wikipedia.org/wiki/XML) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e32c57226c3109ba"></a>
## `apu_version`

Возвращает информацию о версии APR-util в числовой форме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pvsn` | `@apr_version_t` | pointer на structure версии для возврата информации о версии. |

```c
APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )
```

**Нативный результат:** `void`.

**Форма вызова [`apu_version`](../os.lm2#L1976):**

```lm2
os\apr_util\apu_version(input_pvsn)
```

**Реализация C:** [apu_version.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-22)

Источник: [apu_version.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1971) · [apu_version.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-127) · [Адаптер LMX: os.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1971)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ba740464e3b6fd1d"></a>
## `apu_version_string`

Верните информацию о версии APU в виде string.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
APU_DECLARE ( const char * ) apu_version_string ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`apu_version_string`](../os.lm2#L1952):**

```lm2
os\apr_util\apu_version_string()
```

**Реализация C:** [apu_version.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=ru#line-34)

Источник: [apu_version.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-129) · [Адаптер LMX: os.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1946) · [apu_version.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=ru#line-130) · [Адаптер LMX: os.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-1946)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4aaa1548f62a4f22"></a>
## `ldap_get_option`

Читает параметр сеанса LDAP и записывает его значение по переданному адресу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |
| `ldap` | `@LDAP` | Соединение с каталогом LDAP. |
| `option` | `int` | Номер параметра LDAP. |
| `outvalue` | `@` | Куда записать текущее значение параметра. |
| `result_err` | `@@apr_ldap_err_t` | Куда записать адрес пояснения APR к результату. |

**Тип результата LMX:** `int`.

```c
apr_ldap_get_option(pool, ldap, option, outvalue, result_err);
```

**Форма вызова [`ldap_get_option`](../typed/os.lm2#L68):**

```lm2
os\apr_util\ldap_get_option(input_pool input_ldap input_option input_outvalue input_result_err)
```

<a id="worked-capi_4aaa1548f62a4f22"></a>
**Пример на LMX · `ldap_get_option`**

Прочитаем версию протокола действующего сеанса OpenLDAP. Коду 0x0011 соответствует параметр LDAP_OPT_PROTOCOL_VERSION.

```lm2
int: version := 0
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_get_option(pool ldap 0x0011, @version, @detail)
int: usesV3 := status = 0 && version = 3
```

Для сеанса LDAP версии 3 при успешном чтении получим единицу. При ошибке подробности доступны через detail.

**Реализация C** [apr_ldap_option.c:51 (apr_ldap_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4b413b6d75915493"></a>
## `ldap_info`

Записывает название используемой реализации LDAP в поле reason возвращаемой структуры.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |
| `result_err` | `@@apr_ldap_err_t` | Куда записать адрес пояснения APR к результату. |

**Тип результата LMX:** `int`.

```c
apr_ldap_info(pool, result_err);
```

**Форма вызова [`ldap_info`](../typed/os.lm2#L103):**

```lm2
os\apr_util\ldap_info(input_pool input_result_err)
```

<a id="worked-capi_4b413b6d75915493"></a>
**Пример на LMX · `ldap_info`**

Узнаем, с какой реализацией LDAP собрана библиотека. Передадим действующий пул памяти APR и адрес переменной для ответа.

```lm2
@os\apr_util\apr_ldap_err_t: info
int: status := os\apr_util\ldap_info(pool, @info)
int: ready := status = 0 && info != 0
```

При успехе поле reason содержит название реализации. Прочитайте его до очистки пула.

**Реализация C** [apr_ldap_init.c:203 (apr_ldap_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-203)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_48c47bb17372a2ab"></a>
## `ldap_init`

Создаёт объект подключения к каталогу LDAP с заданными именем сервера, портом и режимом защиты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |
| `ldap` | `@@LDAP` | Куда записать адрес созданного соединения. |
| `hostname` | `const: @char` | Имя сервера каталога. |
| `portno` | `int` | Номер порта сервера. |
| `secure` | `int` | Режим защиты соединения, например APR_LDAP_SSL. |
| `result_err` | `@@apr_ldap_err_t` | Куда записать адрес пояснения APR к результату. |

**Тип результата LMX:** `int`.

```c
apr_ldap_init(pool, ldap, hostname, portno, secure, result_err);
```

**Форма вызова [`ldap_init`](../typed/os.lm2#L56):**

```lm2
os\apr_util\ldap_init(input_pool input_ldap input_hostname input_portno input_secure input_result_err)
```

<a id="worked-capi_48c47bb17372a2ab"></a>
**Пример на LMX · `ldap_init`**

Подготовим подключение к серверу из строки C host. Для LDAP поверх TLS выберем порт 636 и режим APR_LDAP_SSL с кодом 1.

```lm2
@os\apr_util\LDAP: connection
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_init(pool, @connection, host 636 1, @detail)
```

Код 0 означает, что дескриптор подготовлен. Аутентификация в каталоге остаётся отдельным шагом.

**Реализация C** [apr_ldap_init.c:147 (apr_ldap_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d00e96a31030c5e"></a>
## `ldap_rebind_init`

Подготавливает блокировку для таблицы повторной аутентификации при перенаправлении LDAP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |

**Тип результата LMX:** `apr_status_t`.

```c
apr_ldap_rebind_init(pool);
```

**Форма вызова [`ldap_rebind_init`](../typed/os.lm2#L76):**

```lm2
os\apr_util\ldap_rebind_init(input_pool)
```

<a id="worked-capi_4d00e96a31030c5e"></a>
**Пример на LMX · `ldap_rebind_init`**

Сервер каталога может перенаправить клиента на другой сервер. До запуска рабочих потоков подготовим таблицу для повторной аутентификации.

```lm2
os\apr_util\apr_status_t: status := os\apr_util\ldap_rebind_init(servicePool)
int: ready := status = 0
```

Нулевой код означает успех. Пул servicePool должен оставаться действительным, пока потоки пользуются таблицей.

**Реализация C** [apr_ldap_rebind.c:76 (apr_ldap_rebind_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=ru#line-76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d6016c025484b8a"></a>
## `ldap_set_option`

Меняет значение выбранного параметра сеанса LDAP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |
| `ldap` | `@LDAP` | Соединение с каталогом LDAP. |
| `option` | `int` | Номер параметра LDAP. |
| `invalue` | `const: @` | Адрес значения нужного параметру типа. |
| `result_err` | `@@apr_ldap_err_t` | Куда записать адрес пояснения APR к результату. |

**Тип результата LMX:** `int`.

```c
apr_ldap_set_option(pool, ldap, option, invalue, result_err);
```

**Форма вызова [`ldap_set_option`](../typed/os.lm2#L115):**

```lm2
os\apr_util\ldap_set_option(input_pool input_ldap input_option input_invalue input_result_err)
```

<a id="worked-capi_2d6016c025484b8a"></a>
**Пример на LMX · `ldap_set_option`**

Выберем версию 3 протокола в созданном сеансе OpenLDAP. Передадим адрес числа 3 для параметра LDAP_OPT_PROTOCOL_VERSION.

```lm2
int: version := 3
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_set_option(pool ldap 0x0011, @version, @detail)
```

При коде 0 сеанс использует выбранную версию. При ошибке проверьте описание причины через detail.

**Реализация C** [apr_ldap_option.c:89 (apr_ldap_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=ru#line-89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_91fcfa5753909a00"></a>
## `ldap_ssl_deinit`

Освобождает ресурсы, выделенные при инициализации защищённых соединений LDAP.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
apr_ldap_ssl_deinit();
```

**Форма вызова [`ldap_ssl_deinit`](../typed/os.lm2#L83):**

```lm2
os\apr_util\ldap_ssl_deinit()
```

<a id="worked-capi_91fcfa5753909a00"></a>
**Пример на LMX · `ldap_ssl_deinit`**

Перед перезапуском службы закроем все соединения LDAP и завершим работу подсистемы TLS.

```lm2
int: status := os\apr_util\ldap_ssl_deinit()
int: finished := status = 0
```

При успехе получим 1. На платформах, где отдельная очистка не нужна, функция тоже возвращает код 0.

**Реализация C** [apr_ldap_init.c:116 (apr_ldap_ssl_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7a3cacdf1c29c9b0"></a>
## `ldap_ssl_init`

Подготавливает поддержку защищённых соединений LDAP с учётом выбранного сертификата.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул памяти APR для данных операции. |
| `cert_auth_file` | `const: @char` | Путь к файлу сертификатов доверенных центров. |
| `cert_file_type` | `int` | Формат файла сертификатов. |
| `result_err` | `@@apr_ldap_err_t` | Куда записать адрес пояснения APR к результату. |

**Тип результата LMX:** `int`.

```c
apr_ldap_ssl_init(pool, cert_auth_file, cert_file_type, result_err);
```

**Форма вызова [`ldap_ssl_init`](../typed/os.lm2#L94):**

```lm2
os\apr_util\ldap_ssl_init(input_pool input_cert_auth_file input_cert_file_type input_result_err)
```

<a id="worked-capi_7a3cacdf1c29c9b0"></a>
**Пример на LMX · `ldap_ssl_init`**

Подготовим подсистему TLS библиотеки LDAP без передачи файла сертификата на этом шаге. Тип файла 0 означает, что формат не задан.

```lm2
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_ssl_init(pool 0 0, @detail)
int: initialized := status = 0
```

Код 0 подтверждает завершение инициализации. Для проверки сертификата сервера потребуются настройки доверенных центров сертификации.

**Реализация C** [apr_ldap_init.c:59 (apr_ldap_ssl_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=ru#line-59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
