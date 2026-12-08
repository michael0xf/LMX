# network_extra:cares — справка по методам

Закреплённая версия исходников: `1.34.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

ares_cancel() отменяет все текущие запросы/решения, которые могут происходить на данном канале. Он не убивает канал, используйте для этого ares_destroy().

**Нативный результат:** `void`.

**Форма вызова [`ares_cancel`](../net.lm2#L7172):**

```lm2
net\dns\cares\ares_cancel(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_cancel.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=ru#line-34)

Источник: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `dnsclass` | `int` | Класс DNS-вопроса, например Internet IN. † |
| `type` | `int` | Тип ресурсной записи DNS, запрошенный вопросом. † |
| `id` | `ushort` | Идентификатор транзакции, записываемый в заголовок DNS-запроса. † |
| `rd` | `int` | Признак установки флага запроса рекурсии DNS. † |
| `buf` | `@@uchar` | Принимает выделенный закодированный пакет DNS-запроса. † |
| `buflen` | `@int` | Длина или размер данных, на которые ссылается `buf`. † |
| `max_udp_size` | `int` | Максимальный размер полезных данных DNS по UDP, объявляемый запросом. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_create_query ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen , int max_udp_size )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова `ares_create_query`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_create_query.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=ru#line-66)

Источник: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_792ff55d21c6ae27"></a>
## `ares_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN void ares_destroy ( ares_channel_t * channel )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_destroy`](../net.lm2#L7177):**

```lm2
net\dns\cares\ares_destroy(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_destroy.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=ru#line-32)

Источник: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_091731932eef1916"></a>
## `ares_destroy_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `@struct_ares_options` | Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики. † |

```c
CARES_EXTERN void ares_destroy_options ( struct ares_options * options )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_destroy_options`](../net.lm2#L7362):**

```lm2
net\dns\cares\ares_destroy_options(input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_options.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-37)

Источник: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@const_struct_ares_addr` | [in] правильно заполненная structure адреса |

**Тип результата LMX:** `@char`.

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

Преобразуйте IP-адрес в format PTR для in-addr.arpa или in6.arpa.

**Результат:** string, представляющая PTR, используйте ares_free_string(), чтобы освободить

**Форма вызова [`ares_dns_addr_to_ptr`](../net.lm2#L7334):**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1496)

Источник: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `@ares_dns_class_t` | [out] pointer, передаваемый по ссылке на class записи |
| `str` | `const_char_ptr` | [in] string для преобразования |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

Преобразовать имя class DNS в виде string в ares_dns_class_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_class_fromstr`](../net.lm2#L6444):**

```lm2
net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-678)

Источник: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `ares_dns_class_t` | [in] DNS class |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

Строковое представление class DNS

**Результат:** string

**Форма вызова [`ares_dns_class_tostr`](../net.lm2#L5445):**

```lm2
net\dns\cares\ares_dns_class_tostr(input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-251)

Источник: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

Строковое представление DNS OpCode

**Результат:** string

**Форма вызова [`ares_dns_opcode_tostr`](../net.lm2#L5477):**

```lm2
net\dns\cares\ares_dns_opcode_tostr(input_opcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-268)

Источник: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `ushort` | [in] Опция Ключ/parameter |

**Тип результата LMX:** `ares_dns_opt_datatype_t`.

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть наилучшее соответствие datatype для интерпретации record parameter.

**Результат:** datatype

**Форма вызова [`ares_dns_opt_get_datatype`](../net.lm2#L5965):**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-830)

Источник: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `ushort` | [in] Опция Ключ/parameter |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть имя, если опция известна.

**Результат:** имя или NULL, если неизвестно.

**Форма вызова [`ares_dns_opt_get_name`](../net.lm2#L5979):**

```lm2
net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-903)

Источник: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_uchar_ptr` | [in] pointer на byte, подлежащие анализу |
| `buf_len` | `size_t` | [in] Длина предоставленного буфера |
| `flags` | `uint` | [in] flag, определяющие способ анализа сообщения. |
| `dnsrec` | `@@ares_dns_record_t` | [out] pointer, передаваемый по ссылке для нового object record DNS, который должен быть вызван вызывающим object с помощью ares_dns_record_destroy(). |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

Разберите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_parse`](../net.lm2#L6051):**

```lm2
net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_parse.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=ru#line-1338)

Источник: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const_char_ptr` | [in] ASCII строковая форма IP-адреса |
| `addr` | `@struct_ares_addr` | [in,out] Необходимо установить member "family" на один из входов AF_UNSPEC, AF_INET, AF_INET6 on. |
| `out_len` | `@size_t` | [out] Длина адреса в двоичной форме |

**Тип результата LMX:** `const_void_ptr`.

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

Преобразуйте любой действительный IP-адрес (ipv4 или ipv6) в структуру ares_addr и верните начальный pointer адреса сетевого byte order и длину адреса (4 или 16).

**Результат:** pointer на начало двоичного адреса или NULL в случае ошибки.

**Форма вызова [`ares_dns_pton`](../net.lm2#L5996):**

```lm2
net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_hosts_file.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=ru#line-103)

Источник: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rcode` | `ares_dns_rcode_t` | [in] Код ответа для конвертации |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

Преобразование кода ответа DNS в виде string в ares_dns_rcode_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rcode_tostr`](../net.lm2#L5509):**

```lm2
net\dns\cares\ares_dns_rcode_tostr(input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-917)

Источник: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qtype` | `@ares_dns_rec_type_t` | [out] pointer, передаваемый по ссылке на type записи записи |
| `str` | `const_char_ptr` | [in] string для преобразования |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

Преобразование type record DNS в виде string в ares_dns_rec_type_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rec_type_fromstr`](../net.lm2#L6458):**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-707)

Источник: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

Строковое представление type record DNS

**Результат:** string

**Форма вызова [`ares_dns_rec_type_tostr`](../net.lm2#L5531):**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-204)

Источник: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@@ares_dns_record_t` | [out] pointer, передаваемый по ссылке для вновь выделенного object record.  Вызывающий object должен вызвать ares_dns_record_destroy(). |
| `id` | `ushort` | [in] DNS Запрос ID.  При структурировании нового запроса для отправки с помощью ares_send() это значение должно быть равно нулю. |
| `flags` | `ushort` | [in] DNS flag из \ares_dns_flags_t |
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode (обычно ARES_OPCODE_QUERY) |
| `rcode` | `ares_dns_rcode_t` | [in] DNS RCode |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_create ( ares_dns_record_t * * dnsrec , unsigned short id , unsigned short flags , ares_dns_opcode_t opcode , ares_dns_rcode_t rcode )
```

Создайте новый object record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_create`](../net.lm2#L7066):**

```lm2
net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-52)

Источник: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

Уничтожить object record DNS.

**Нативный результат:** `void`.

**Форма вызова [`ares_dns_record_destroy`](../net.lm2#L7192):**

```lm2
net\dns\cares\ares_dns_record_destroy(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-223)

Источник: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |

**Тип результата LMX:** `@ares_dns_record_t`.

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

Дублируйте полное сообщение DNS. При этом не копируются внутренние элементы (например, возможность уменьшения ttl).

**Результат:** дублированный object record DNS или NULL из-за нехватки memory.

**Форма вызова [`ares_dns_record_duplicate`](../net.lm2#L7248):**

```lm2
net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1695)

Источник: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

Получите flag record DNS.

**Результат:** Один или несколько \ares_dns_flags_t

**Форма вызова [`ares_dns_record_get_flags`](../net.lm2#L7270):**

```lm2
net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-109)

Источник: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

Получите запрос DNS ID

**Результат:** DNS идентификатор запроса

**Форма вызова [`ares_dns_record_get_id`](../net.lm2#L7277):**

```lm2
net\dns\cares\ares_dns_record_get_id(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-92)

Источник: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ares_dns_opcode_t`.

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

Получить OpCode record DNS.

**Результат:** код операции

**Форма вызова [`ares_dns_record_get_opcode`](../net.lm2#L7226):**

```lm2
net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-117)

Источник: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ares_dns_rcode_t`.

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

Получить RCode record DNS

**Результат:** rcode

**Форма вызова [`ares_dns_record_get_rcode`](../net.lm2#L7237):**

```lm2
net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-125)

Источник: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `name` | `const_char_ptr` | [in] Имя/имя хоста запроса |
| `qtype` | `ares_dns_rec_type_t` | [in] type запроса |
| `qclass` | `ares_dns_class_t` | [in] class запроса (обычно ARES_CLASS_IN) |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

Добавьте запрос к record DNS. Обычно record содержит только запрос 1. Большинство серверов DNS отклоняют запросы, содержащие более 1 вопросов.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_add`](../net.lm2#L6508):**

```lm2
net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-252)

Источник: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

Получите количество запросов в record DNS.

**Результат:** количество запросов

**Форма вызова [`ares_dns_record_query_cnt`](../net.lm2#L7259):**

```lm2
net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-244)

Источник: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index запроса |
| `name` | `const_char_ptr_ptr` | [out] Опционально.  Возвращает имя, при необходимости может передаваться NULL. Этот pointer станет недействительным при любом вызове ares_dns_record_query_set_name(). |
| `qtype` | `@ares_dns_rec_type_t` | [out] Опционально.  Возвращает type record, может передаваться NULL. |
| `qclass` | `@ares_dns_class_t` | [out] Опционально.  Возвращает class, может передавать NULL. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

Получите данные о запросе по предоставленному index.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_get`](../net.lm2#L6835):**

```lm2
net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-323)

Источник: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `name` | `const_char_ptr` | [in] Имя для замены. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

Замените название вопроса на новое. Это можно использовать при выполнении поиска с псевдонимами.

Обратите внимание, что это сделает недействительным pointer имени, возвращаемый функцией ares_dns_record_query_get().

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_name`](../net.lm2#L6541):**

```lm2
net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-283)

Источник: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `qtype` | `ares_dns_rec_type_t` | [in] type record для использования в качестве замены. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_type ( ares_dns_record_t * dnsrec , size_t idx , ares_dns_rec_type_t qtype )
```

Замените type вопроса другим type. Это можно использовать, когда необходимо запросить более одного class адресов (например, A и AAAA).

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_type`](../net.lm2#L6525):**

```lm2
net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-306)

Источник: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr_out` | `@@ares_dns_rr_t` | [out] pointer на созданную record ресурса.  Этот pointer принадлежит самой record DNS, он доступен только для облегчения добавления field, специфичных для RR. |
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для добавления record ресурса. |
| `name` | `const_char_ptr` | [in] Имя record ресурса/имя хоста |
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `rclass` | `ares_dns_class_t` | [in] class |
| `ttl` | `uint` | [in] TTL |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

Добавьте record ресурса в record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_rr_add`](../net.lm2#L7091):**

```lm2
net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-396)

Источник: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел.  ARES_SECTION_ANSWER используется чаще всего. |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

Получите количество record ресурсов в соответствующем разделе.

**Результат:** количество record ресурсов.

**Форма вызова [`ares_dns_record_rr_cnt`](../net.lm2#L6781):**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-349)

Источник: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_del ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Удалить record ресурса на основе раздела и index

**Результат:** ARES_SUCCESS в случае успеха, в противном случае — error code.

**Форма вызова [`ares_dns_record_rr_del`](../net.lm2#L6474):**

```lm2
net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-450)

Источник: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

**Тип результата LMX:** `@ares_dns_rr_t`.

```c
CARES_EXTERN ares_dns_rr_t * ares_dns_record_rr_get ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите доступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае — записываемый pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get`](../net.lm2#L6489):**

```lm2
net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-474)

Источник: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

**Тип результата LMX:** `@const_ares_dns_rr_t`.

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите недоступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае константный pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get_const`](../net.lm2#L6797):**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-499)

Источник: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `id` | `ushort` | [in] DNS Идентификатор запроса |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

Перезаписать идентификатор запроса DNS.

**Результат:** ARES_TRUE в случае успеха, ARES_FALSE в случае ошибки использования.

**Форма вызова [`ares_dns_record_set_id`](../net.lm2#L6555):**

```lm2
net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-100)

Источник: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const_uchar_ptr` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Добавьте данные значения двоичного array (ABINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение будет добавлено как последний элемент array.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_add_abin`](../net.lm2#L6591):**

```lm2
net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-925)

Источник: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index для удаления |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx )
```

Удалить данные значения двоичного array (ABINP) для указанной record ресурса и ключа по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение в index будет удалено.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_del_abin`](../net.lm2#L6653):**

```lm2
net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-908)

Источник: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `ushort` | [in] Идентификатор ключа record опции. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_opt_byid ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt )
```

Удалите опцию для RR по идентификатору.

**Результат:** ARES_SUCCESS, если удален, ARES_ENOTFOUND, если не найден.

**Форма вызова [`ares_dns_rr_del_opt_byid`](../net.lm2#L6703):**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1459)

Источник: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index значения для получения |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

**Тип результата LMX:** `const_uchar_ptr`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

Получите pointer на данные двоичного array по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Если ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину. Если вы хотите объединить все элементы array, вместо этого можно использовать ares_dns_rr_get_bin().

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_abin`](../net.lm2#L6996):**

```lm2
net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-890)

Источник: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите счетчик array сохраненных двоичных значений. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP.

**Результат:** количество значений

**Форма вызова [`ares_dns_rr_get_abin_cnt`](../net.lm2#L6890):**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-873)

Источник: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `@const_struct_in_addr`.

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv4. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** pointer на адрес ipv4 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr`](../net.lm2#L6876):**

```lm2
net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-748)

Источник: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `@const_struct_ares_in6_addr`.

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv6. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** pointer на адрес ipv6 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr6`](../net.lm2#L6863):**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-765)

Источник: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

**Тип результата LMX:** `const_uchar_ptr`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

Получите pointer на двоичные данные. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP,  или ARES_DATATYPE_ABINP. Если BINP или ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину.

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_bin`](../net.lm2#L6955):**

```lm2
net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-833)

Источник: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `ares_dns_class_t`.

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

Получить class record ресурса

**Результат:** class

**Форма вызова [`ares_dns_rr_get_class`](../net.lm2#L7289):**

```lm2
net\dns\cares\ares_dns_rr_get_class(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-521)

Источник: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `cnt` | `@size_t` | [out] Количество возвращенных ключей |

**Тип результата LMX:** `@const_ares_dns_rr_key_t`.

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

Получите список ключей record ресурсов, которые можно установить или получить для type record ресурса.

**Результат:** array ключей, связанных с record ресурса

**Форма вызова [`ares_dns_rr_get_keys`](../net.lm2#L5950):**

```lm2
net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-603)

Источник: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

Получить имя/имя хоста record ресурса

**Результат:** Имя

**Форма вызова [`ares_dns_rr_get_name`](../net.lm2#L7311):**

```lm2
net\dns\cares\ares_dns_rr_get_name(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-505)

Источник: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index record опциона |
| `val` | `const_uchar_ptr_ptr` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений.  Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

Получите опцию RR по index.

**Результат:** Ключ/идентификатор опции в случае успеха, 65535 в случае неправильного использования.

**Форма вызова [`ares_dns_rr_get_opt`](../net.lm2#L6976):**

```lm2
net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1018)

Источник: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `ushort` | [in] Идентификатор ключа record опции (это не index). |
| `val` | `const_uchar_ptr_ptr` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений. Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

Получите опцию для RR по ключу/идентификатору опции.

**Результат:** ARES_TRUE при успехе, ARES_FALSE при неправильном использовании.

**Форма вызова [`ares_dns_rr_get_opt_byid`](../net.lm2#L7017):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1056)

Источник: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите количество опций, сохраненных для RR.

**Результат:** count или 0, если нет.

**Форма вызова [`ares_dns_rr_get_opt_cnt`](../net.lm2#L6898):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1001)

Источник: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить pointer на string. Может использоваться только с ключами с datatype ARES_DATATYPE_STR и ARES_DATATYPE_NAME.

**Результат:** string pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_str`](../net.lm2#L6850):**

```lm2
net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-983)

Источник: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

Получите record ресурса TTL.

**Результат:** TTL

**Форма вызова [`ares_dns_rr_get_ttl`](../net.lm2#L7322):**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-529)

Источник: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

Получить type record ресурса

**Результат:** type

**Форма вызова [`ares_dns_rr_get_type`](../net.lm2#L7300):**

```lm2
net\dns\cares\ares_dns_rr_get_type(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-513)

Источник: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите 16-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** 16-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u16`](../net.lm2#L6937):**

```lm2
net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-799)

Источник: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 32-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** 32-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u32`](../net.lm2#L6924):**

```lm2
net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-816)

Источник: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `uchar`.

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 8-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** 8-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u8`](../net.lm2#L6911):**

```lm2
net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-782)

Источник: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

**Тип результата LMX:** `ares_dns_datatype_t`.

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

Получите datatype, связанный с ключом record ресурса.

**Результат:** datatype

**Форма вызова [`ares_dns_rr_key_datatype`](../net.lm2#L5563):**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-466)

Источник: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

**Тип результата LMX:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

Получите type record ресурса DNS, связанный с ключом record ресурса.

**Результат:** DNS type record ресурса

**Форма вызова [`ares_dns_rr_key_to_rec_type`](../net.lm2#L5574):**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-191)

Источник: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] DNS Ресурсный parameter record |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

Строковое представление parameter record ресурса DNS

**Результат:** string

**Форма вызова [`ares_dns_rr_key_tostr`](../net.lm2#L5585):**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-285)

Источник: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `@const_struct_in_addr` | [in] pointer на адрес ipv4, который нужно использовать. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

Установите datatype адреса ipv4 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr`](../net.lm2#L6636):**

```lm2
net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1105)

Источник: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `@const_struct_ares_in6_addr` | [in] pointer на IPv6-адрес, который нужно использовать. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

Установите datatype адреса ipv6 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr6`](../net.lm2#L6619):**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1123)

Источник: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const_uchar_ptr` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Установите двоичные данные (BIN или BINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN или ARES_DATATYPE_BINP.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_bin`](../net.lm2#L6602):**

```lm2
net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1242)

Источник: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `ushort` | [in] Идентификатор ключа record опции. |
| `val` | `const_uchar_ptr` | [out] Опционально. Значение, которое можно связать с опцией. |
| `val_len` | `size_t` | [out] Длина переданного значения. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

Установите опцию для RR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_opt`](../net.lm2#L6739):**

```lm2
net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1424)

Источник: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const_char_ptr` | [in] pointer на string, которую необходимо установить. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

Установите строковые данные для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_STR или ARES_DATATYPE_NAME.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_str`](../net.lm2#L6572):**

```lm2
net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1314)

Источник: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `ushort` | [in] 16-битное integer без знака |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u16 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short val )
```

Установите 16-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u16`](../net.lm2#L6719):**

```lm2
net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1160)

Источник: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `uint` | [in] 32-битное integer без знака |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u32 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned int val )
```

Установите 32-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u32`](../net.lm2#L6687):**

```lm2
net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1178)

Источник: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `uchar` | [in] 8-битное integer без знака |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u8 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned char val )
```

Установите 8-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u8`](../net.lm2#L6670):**

```lm2
net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_record.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1142)

Источник: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `section` | `ares_dns_section_t` | Раздел [in] |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

Строковое представление раздела record ресурса DNS

**Результат:** string

**Форма вызова [`ares_dns_section_tostr`](../net.lm2#L5617):**

```lm2
net\dns\cares\ares_dns_section_tostr(input_section)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_mapping.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-752)

Источник: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |
| `buf` | `@@uchar` | [out] pointer, передаваемый по ссылке, который необходимо заполнить сообщением DNS.  Вызывающий объект должен вызвать ares_free_string(). |
| `buf_len` | `@size_t` | [out] Длина возвращенного buffer, содержащего сообщение DNS. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

Напишите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_write`](../net.lm2#L6814):**

```lm2
net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_dns_write.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=ru#line-1201)

Источник: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `src` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

ares_dup() дублирует handle канала со всеми его параметрами и возвращает новый handle канала.

**Нативный результат:** `int`.

**Форма вызова [`ares_dup`](../net.lm2#L7030):**

```lm2
net\dns\cares\ares_dup(input_dest input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-473)

Источник: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `const_uchar_ptr` | Начало имени или строки в кодировании DNS внутри исходного пакета. † |
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `s` | `@@char` | Принимает выделенную декодированную строку или DNS-имя. † |
| `enclen` | `@long` | Принимает число байтов исходного пакета, занятых закодированным именем или строкой. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_expand_name`](../net.lm2#L6014):**

```lm2
net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_expand_name.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=ru#line-84)

Источник: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `const_uchar_ptr` | Начало имени или строки в кодировании DNS внутри исходного пакета. † |
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `s` | `@@uchar` | Принимает выделенную декодированную строку или DNS-имя. † |
| `enclen` | `@long` | Принимает число байтов исходного пакета, занятых закодированным именем или строкой. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_expand_string`](../net.lm2#L6032):**

```lm2
net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_expand_string.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=ru#line-93)

Источник: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `read_fds` | `@fd_set` | Принимает сокеты резолвера для наблюдения за выбранной готовностью чтения или записи. † |
| `write_fds` | `@fd_set` | Принимает сокеты резолвера для наблюдения за выбранной готовностью чтения или записи. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_fds`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_fds.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=ru#line-30)

Источник: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dataptr` | `@` | Освобождаемые данные результата c-ares. † |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

* ares_free_data() — внешняя function API. * * Эта function должна использоваться приложением для освобождения memory данных, * которая была выделена внутри некоторой function c-ares и для которой pointer * уже был возвращен вызывающему приложению. Список * function c-ares, возвращающих pointer, которые необходимо освободить с помощью этой * function: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

**Нативный результат:** `void`.

**Форма вызова [`ares_free_data`](../net.lm2#L7135):**

```lm2
net\dns\cares\ares_free_data(input_dataptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_data.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=ru#line-46)

Источник: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68fdf2dc52c98222"></a>
## `ares_free_hostent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `host` | `@struct_hostent` | Освобождаемая структура результата адресов узла. † |

```c
CARES_EXTERN void ares_free_hostent ( struct hostent * host )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_free_hostent`](../net.lm2#L7371):**

```lm2
net\dns\cares\ares_free_hostent(input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_free_hostent.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=ru#line-33)

Источник: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c49114d93684ea26"></a>
## `ares_free_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@` | Строка, выделенная c-ares и теперь освобождаемая. † |

```c
CARES_EXTERN void ares_free_string ( void * str )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_free_string`](../net.lm2#L7143):**

```lm2
net\dns\cares\ares_free_string(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_free_string.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=ru#line-30)

Источник: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5f018e78b7c0d450"></a>
## `ares_freeaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ai` | `@struct_ares_addrinfo` | Освобождаемый список разрешённых адресов. † |

```c
CARES_EXTERN void ares_freeaddrinfo ( struct ares_addrinfo * ai )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_freeaddrinfo`](../net.lm2#L7353):**

```lm2
net\dns\cares\ares_freeaddrinfo(input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_freeaddrinfo.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=ru#line-57)

Источник: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@@struct_ares_addr_node` | Принимает список настроенных DNS-серверов, включая порты, если они запрошены. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1153)

Источник: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

**Тип результата LMX:** `@char`.

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Нативный результат:** `char *`.

**Форма вызова [`ares_get_servers_csv`](../net.lm2#L7202):**

```lm2
net\dns\cares\ares_get_servers_csv(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_update_servers.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1358)

Источник: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@@struct_ares_addr_port_node` | Принимает список настроенных DNS-серверов, включая порты, если они запрошены. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1208)

Источник: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `node` | `const_char_ptr` | Имя узла или текстовый адрес для разрешения. † |
| `service` | `const_char_ptr` | Имя сервиса или текстовый номер порта для разрешаемого адреса. † |
| `hints` | `@const_struct_ares_addrinfo_hints` | Ограничения разрешения адресов: семейство адресов, тип сокета и протокол. † |
| `callback` | `ares_addrinfo_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_getaddrinfo`](../net.lm2#L6254):**

```lm2
net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_getaddrinfo.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=ru#line-756)

Источник: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `addr` | `const_void_ptr` | Двоичный IP-адрес, для которого запрашиваются обратные DNS-сведения об узле. † |
| `addrlen` | `int` | Длина или размер данных, на которые ссылается `addr`. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `callback` | `ares_host_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_gethostbyaddr`](../net.lm2#L6301):**

```lm2
net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_gethostbyaddr.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=ru#line-108)

Источник: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `callback` | `ares_host_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Форма вызова `ares_gethostbyname`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_gethostbyname.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-99)

Источник: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `host` | `@@struct_hostent` | Принимает сведения об узле и адресах из локального файла hosts. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_gethostbyname_file`](../net.lm2#L6270):**

```lm2
net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_gethostbyname.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-329)

Источник: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `sa` | `@const_struct_sockaddr` | Адрес сокета, для которого запрашиваются имена узла и сервиса. † |
| `salen` | `ares_socklen_t` | Длина или размер данных, на которые ссылается `sa`. † |
| `flags` | `int` | Флаги получения имён, управляющие числовыми формами и обязательным разрешением узла или сервиса. † |
| `callback` | `ares_nameinfo_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_getnameinfo`](../net.lm2#L6417):**

```lm2
net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_getnameinfo.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=ru#line-188)

Источник: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `socks` | `@ares_socket_t` | Массив для сокетов резолвера, участвующих в ожидающих запросах. † |
| `numsocks` | `int` | Количество элементов `socks`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_getsock`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_getsock.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=ru#line-29)

Источник: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `src` | `const_void_ptr` | Двоичный сетевой адрес для текстового форматирования. † |
| `dst` | `@char` | Целевой буфер для текстового сетевого адреса. † |
| `size` | `ares_socklen_t` | Вместимость целевого буфера текстового адреса в байтах. † |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

char * inet_ntop(af, src, dst, size) преобразует адрес сетевого format в format представления.

**Результат:** pointer на адрес format представления («dst») или NULL (см. номер ошибки).
автор:
Пол Викси, 1996.

**Форма вызова [`ares_inet_ntop`](../net.lm2#L6104):**

```lm2
net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inet_ntop.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=ru#line-64)

Источник: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `src` | `const_char_ptr` | Текстовый адрес IPv4/IPv6 для разбора. † |
| `dst` | `@` | Место записи разобранного двоичного IP-адреса. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

int inet_pton(af, src, dst) преобразует адрес (не сеть) из представления в сетевой format, например POSIX inet_pton(). Длина префикса "/bits" обозначает префикс, а не адрес (RFC 4291 раздел 2.3 по сравнению с текстовыми формами адреса из раздела 2.2), и отклоняется; В случае успеха dst всегда записывается полностью (4 byte для AF_INET, 16 byte для AF_INET6). Для сети с длиной префикса используйте ares_inet_net_pton().

**Результат:** 1 в случае успеха, 0, если src не является допустимым адресом для af (как это делает POSIX
inet_pton()  для любого неразбираемого ввода), или -1 с errno, установленным в EAFNOSUPPORT, если af не поддерживается.

**Форма вызова [`ares_inet_pton`](../net.lm2#L6086):**

```lm2
net\dns\cares\ares_inet_pton(input_af input_src input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [inet_net_pton.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=ru#line-443)

Источник: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

Из бионических источников

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Форма вызова `ares_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_init.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-67)

Источник: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `options` | `@const_struct_ares_options` | Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики. † |
| `optmask` | `int` | Маска полей переданных настроек резолвера, содержащих действующие значения. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_init_options`](../net.lm2#L7044):**

```lm2
net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-256)

Источник: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8addecd50cc7713"></a>
## `ares_library_android_initialized`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_library_android_initialized ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_library_android_initialized`](../net.lm2#L7110):**

```lm2
net\dns\cares\ares_library_android_initialized()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [ares_android.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-234)

Источник: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d80d92fb038d9e2e"></a>
## `ares_library_cleanup`

### Аргументы

Без аргументов.

```c
CARES_EXTERN void ares_library_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_library_cleanup`](../net.lm2#L7122):**

```lm2
net\dns\cares\ares_library_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [ares_library_init.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-158)

Источник: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a55036aae11e3df"></a>
## `ares_library_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | Флаги инициализации библиотеки для настройки сетевой поддержки платформы. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_library_init ( int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_library_init`](../net.lm2#L5916):**

```lm2
net\dns\cares\ares_library_init(input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_library_init.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-128)

Источник: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6baf33201308c6cb"></a>
## `ares_library_init_android`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connectivity_manager` | `jobject` | Объект Android ConnectivityManager для получения настроек DNS и сети. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_library_init_android ( jobject connectivity_manager )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_library_init_android`](../net.lm2#L5936):**

```lm2
net\dns\cares\ares_library_init_android(input_connectivity_manager)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_android.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-107)

Источник: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_698a5eec775b2fb5"></a>
## `ares_library_init_jvm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jvm` | `@JavaVM` | Java VM для доступа к настройкам DNS через Android/JNI. † |

```c
CARES_EXTERN void ares_library_init_jvm ( JavaVM * jvm )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_library_init_jvm`](../net.lm2#L7152):**

```lm2
net\dns\cares\ares_library_init_jvm(input_jvm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_android.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-102)

Источник: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc92568cc42f1100"></a>
## `ares_library_init_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | Флаги инициализации библиотеки для настройки сетевой поддержки платформы. † |
| `amalloc` | `ares_library_init_mem_amalloc_callback` | Обработчик выделения блоков памяти c-ares. † |
| `afree` | `ares_library_init_mem_afree_callback` | Обработчик освобождения блоков памяти c-ares. † |
| `arealloc` | `ares_library_init_mem_arealloc_callback` | Обработчик изменения размера блоков памяти c-ares. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_library_init_mem ( int flags , void * ( * amalloc ) ( size_t size ) , void ( * afree ) ( void * ptr ) , void * ( * arealloc ) ( void * ptr , size_t size ) )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_library_init_mem`](../net.lm2#L6067):**

```lm2
net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_library_init.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-142)

Источник: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cd8b686efdaccac9"></a>
## `ares_library_initialized`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_library_initialized ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_library_initialized`](../net.lm2#L7115):**

```lm2
net\dns\cares\ares_library_initialized()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [ares_library_init.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-179)

Источник: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `dnsclass` | `int` | Класс DNS-вопроса, например Internet IN. † |
| `type` | `int` | Тип ресурсной записи DNS, запрошенный вопросом. † |
| `id` | `ushort` | Идентификатор транзакции, записываемый в заголовок DNS-запроса. † |
| `rd` | `int` | Признак установки флага запроса рекурсии DNS. † |
| `buf` | `@@uchar` | Принимает выделенный закодированный пакет DNS-запроса. † |
| `buflen` | `@int` | Длина или размер данных, на которые ссылается `buf`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_mkquery ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова `ares_mkquery`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_create_query.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=ru#line-74)

Источник: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |
| `addrttls` | `@struct_ares_addrttl` | Массив для разрешённых IP-адресов вместе со значениями времени жизни DNS. † |
| `naddrttls` | `@int` | Количество элементов `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

* Анализируем buffer, начиная с *abuf и длиной alen byte, * ранее полученный в результате вызова ares_search. Поместите результаты в *host, если оно не равно нулю. * Кроме того, если значение addrttls не равно null, поместите в этот array до *naddrttls IPv4-address вместе с * их TTL и задайте для *naddrttls количество address, * записанных таким образом.

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_a_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_a_reply.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=ru#line-48)

Источник: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |
| `addrttls` | `@struct_ares_addr6ttl` | Массив для разрешённых IP-адресов вместе со значениями времени жизни DNS. † |
| `naddrttls` | `@int` | Количество элементов `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_aaaa_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addr6ttl * addrttls , int * naddrttls )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_aaaa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_aaaa_reply.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_aaaa_reply.c&lang=ru#line-51)

Источник: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `caa_out` | `@@struct_ares_caa_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_caa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_caa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=ru#line-30)

Источник: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `mx_out` | `@@struct_ares_mx_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_mx_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_mx_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=ru#line-30)

Источник: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `naptr_out` | `@@struct_ares_naptr_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_naptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_naptr_reply.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=ru#line-29)

Источник: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ns_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_ns_reply.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=ru#line-39)

Источник: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `addr` | `const_void_ptr` | Двоичный IP-адрес, для которого запрашиваются обратные DNS-сведения об узле. † |
| `addrlen` | `int` | Длина или размер данных, на которые ссылается `addr`. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_ptr_reply.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=ru#line-186)

Источник: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `soa_out` | `@@struct_ares_soa_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_soa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_soa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=ru#line-30)

Источник: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `srv_out` | `@@struct_ares_srv_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_srv_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_srv_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=ru#line-30)

Источник: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `txt_out` | `@@struct_ares_txt_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_txt_reply.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-126)

Источник: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `txt_out` | `@@struct_ares_txt_ext` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply_ext`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_txt_reply.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-136)

Источник: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `uri_out` | `@@struct_ares_uri_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_uri_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_uri_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=ru#line-30)

Источник: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `read_fds` | `@fd_set` | Набор готовых сокетов, возвращённый циклом событий для ожидающей работы DNS. † |
| `write_fds` | `@fd_set` | Набор готовых сокетов, возвращённый циклом событий для ожидающей работы DNS. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

На проводе произошло что-то интересное, или произошел timeout. Посмотрите, что происходит, и отреагируйте соответствующим образом.

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Форма вызова `ares_process`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_process.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-409)

Источник: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a37d80311d6830f"></a>
## `ares_process_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `read_fd` | `ares_socket_t` | Сокет резолвера, сообщённый как готовый к чтению. † |
| `write_fd` | `ares_socket_t` | Сокет резолвера, сообщённый как готовый к записи. † |

```c
CARES_EXTERN void ares_process_fd ( ares_channel_t * channel , ares_socket_t read_fd , ares_socket_t write_fd )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_process_fd`](../net.lm2#L6169):**

```lm2
net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_process.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-342)

Источник: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал Ares |
| `events` | `@const_ares_fd_events_t` | [in] array file descriptor с событиями.  Может быть NULL, если нет событий, но может быть timeout для обработки. |
| `nevents` | `size_t` | [in] Количество элементов в array событий.  Может быть 0, если нет событий, но может быть timeout для обработки. |
| `flags` | `uint` | [in] flag для изменения поведения команды процесса. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

Обработка событий для нескольких file descriptor на основе mask событий, связанной с каждым file descriptor. Рекомендуется вызывать ares_process_fd() несколько раз, поскольку это приведет к срабатыванию дополнительной логики, такой как обработка timeout при каждом вызове.

**Результат:** ARES_ENOMEM при нехватке memory, ARES_EFORMERR при неправильном использовании, в противном случае ARES_SUCCESS

**Форма вызова [`ares_process_fds`](../net.lm2#L6379):**

```lm2
net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_process.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-326)

Источник: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_43e22a64386cf964"></a>
## `ares_process_pending_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN void ares_process_pending_write ( ares_channel_t * channel )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_process_pending_write`](../net.lm2#L7182):**

```lm2
net\dns\cares\ares_process_pending_write(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_process.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-483)

Источник: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `dnsclass` | `int` | Класс DNS-вопроса, например Internet IN. † |
| `type` | `int` | Тип ресурсной записи DNS, запрошенный вопросом. † |
| `callback` | `ares_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void ares_query ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void`.

**Форма вызова `ares_query`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_query.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=ru#line-138)

Источник: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `name` | `const_char_ptr` | [in] Имя запроса |
| `dnsclass` | `ares_dns_class_t` | [in] DNS class |
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `@ushort` | [out] Запрос ID |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Выполните запрос DNS с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_query_dnsrec`](../net.lm2#L6235):**

```lm2
net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_query.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=ru#line-115)

Источник: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | [in] Инициализированный канал Ares |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

Получите общее количество активных запросов, ожидающих ответов от серверов. Некоторые запросы c-ares могут порождать несколько запросов, например ares_getaddrinfo() при использовании AF_UNSPEC, что будет отражено в этом числе.

**Результат:** Количество активных запросов к серверам

**Форма вызова [`ares_queue_active_queries`](../net.lm2#L7214):**

```lm2
net\dns\cares\ares_queue_active_queries(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_send.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-356)

Источник: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал Ares |
| `timeout_ms` | `int` | [in] Количество миллисекунд ожидания опустошения queue. -1 для бесконечности. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

Блокировать до тех пор, пока не будет получено уведомление о том, что в queue больше нет запросов или пока не истечет указанное timeout.

Должно быть, уже не удерживается lock канала, только публичная function.

**Результат:** ARES_ENOTIMP, если не реализована поддержка потоков, ARES_ETIMEOUT, если истекает запрошенный timeout, ARES_SUCCESS, когда queue пуста.

**Форма вызова [`ares_queue_wait_empty`](../net.lm2#L6316):**

```lm2
net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_threads.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-551)

Источник: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211) · [ares.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1220)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_741974da32c24070"></a>
## `ares_reinit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_reinit ( ares_channel_t * channel )
```

**Нативный результат:** `ares_status_t`.

**Форма вызова [`ares_reinit`](../net.lm2#L7162):**

```lm2
net\dns\cares\ares_reinit(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-425)

Источник: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `options` | `@struct_ares_options` | Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики. † |
| `optmask` | `@int` | Принимает маску полей настроек, заполненных резолвером. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_save_options`](../net.lm2#L6753):**

```lm2
net\dns\cares\ares_save_options(input_channel input_options input_optmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_options.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-249)

Источник: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const_char_ptr` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `dnsclass` | `int` | Класс DNS-вопроса, например Internet IN. † |
| `type` | `int` | Тип ресурсной записи DNS, запрошенный вопросом. † |
| `callback` | `ares_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

Найдите имя DNS по заданному class и type. Обертка вокруг ares_search_int(), в которой сначала создается record DNS для поиска.

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Форма вызова `ares_search`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_search.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-431)

Источник: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `@const_ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

Найдите полное сообщение DNS.

Найдите record DNS. Обертка ares_search_int().

**Результат:** Один из status code c-ares.  Во всех случаях, за исключением ARES_EFORMERR из-за неправильного использования, этот error code также будет отправлен в предоставленный callback.

**Форма вызова [`ares_search_dnsrec`](../net.lm2#L6357):**

```lm2
net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_search.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-478)

Источник: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871) · [ares.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L882)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `qbuf` | `const_uchar_ptr` | Закодированный пакет DNS-запроса для передачи. † |
| `qlen` | `int` | Длина закодированного пакета DNS-запроса в байтах. † |
| `callback` | `ares_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Форма вызова `ares_send`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_send.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-318)

Источник: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `@const_ares_dns_record_t` | [in] DNS record для отправки |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `@ushort` | [out] Запрос ID |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Отправьте запрос DNS как ares_dns_record_t с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_send_dnsrec`](../net.lm2#L6337):**

```lm2
net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_send.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-293)

Источник: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_dev_name` | `const_char_ptr` | Имя локального сетевого устройства для привязки исходящих DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

local_dev_name должен заканчиваться нулем.

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_dev`](../net.lm2#L6181):**

```lm2
net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-596)

Источник: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526) · [ares.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L527)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_ip` | `uint` | Локальный IPv4-адрес источника DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

Следующие 3 настраивают локальную binding для исходящего соединения socket. Используйте их для указания источника IP и/или сетевого устройства в многосетевых системах.

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_ip4`](../net.lm2#L6430):**

```lm2
net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-574)

Источник: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_ip6` | `const_uchar_ptr` | Байты локального IPv6-адреса источника DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

local_ip6 должен иметь длину 16 byte.

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_ip6`](../net.lm2#L6282):**

```lm2
net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-585)

Источник: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522) · [ares.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L523)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95ed920f8fd47384"></a>
## `ares_set_pending_write_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `callback` | `ares_pending_write_cb` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN void ares_set_pending_write_cb ( ares_channel_t * channel , ares_pending_write_cb callback , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_pending_write_cb`](../net.lm2#L6117):**

```lm2
net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_socket.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-445)

Источник: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b75362b8fd7ff0dd"></a>
## `ares_set_server_state_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `callback` | `ares_server_state_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN void ares_set_server_state_callback ( ares_channel_t * channel , ares_server_state_callback callback , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_server_state_callback`](../net.lm2#L6130):**

```lm2
net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_update_servers.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1398)

Источник: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@const_struct_ares_addr_node` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Форма вызова `ares_set_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1265)

Источник: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const_char_ptr` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

format входящей string: хост[:порт][,хост[:порт]]...

Мы все равно продолжим и будем чтить порты

**Нативный результат:** `int`.

**Форма вызова [`ares_set_servers_csv`](../net.lm2#L6193):**

```lm2
net\dns\cares\ares_set_servers_csv(input_channel input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_update_servers.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1348)

Источник: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184) · [ares.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1185)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@const_struct_ares_addr_port_node` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Форма вызова `ares_set_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1289)

Источник: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const_char_ptr` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_set_servers_ports_csv`](../net.lm2#L6199):**

```lm2
net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_update_servers.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1353)

Источник: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fdfc5ebc0e98255"></a>
## `ares_set_socket_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `callback` | `ares_sock_create_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN void ares_set_socket_callback ( ares_channel_t * channel , ares_sock_create_callback callback , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_socket_callback`](../net.lm2#L6156):**

```lm2
net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_socket.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-424)

Источник: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8f5e9ed10e6718d"></a>
## `ares_set_socket_configure_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `callback` | `ares_sock_config_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN void ares_set_socket_configure_callback ( ares_channel_t * channel , ares_sock_config_callback callback , void * user_data )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_socket_configure_callback`](../net.lm2#L6143):**

```lm2
net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_socket.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-434)

Источник: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `funcs` | `@const_struct_ares_socket_functions` | Пользовательская таблица операций сокетов для сетевого ввода-вывода DNS. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Форма вызова `ares_set_socket_functions`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_set_socket_functions.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-579)

Источник: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал c-ares. |
| `funcs` | `@const_struct_ares_socket_functions_ex` | [in] structure, регистрирующая реализации различных function.  См. определение structure. Это будет продублировано и не обязательно должно существовать после жизни этого вызова. |
| `user_data` | `@` | [in] Пользовательские данные, которые будут передаваться при каждом вызове зарегистрированных callback. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

Переопределите собственные function socket для OS с помощью предоставленного набора. Можно указать дополнительный преобразователь пользовательских данных, который будет передаваться в каждый зарегистрированный callback. Заменяет ares_set_socket_functions().

**Результат:** ARES_SUCCESS в случае успеха или другой error code, например ARES_EFORMERR, в случае неправильного использования.

**Форма вызова [`ares_set_socket_functions_ex`](../net.lm2#L6398):**

```lm2
net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_set_socket_functions.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-89)

Источник: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `sortstr` | `const_char_ptr` | Спецификация сортировки адресов, управляющая порядком возвращаемых адресов. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_set_sortlist`](../net.lm2#L6210):**

```lm2
net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_init.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-609)

Источник: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `int` | Код ошибки или состояния c-ares, описание которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ares_strerror`](../net.lm2#L5907):**

```lm2
net\dns\cares\ares_strerror(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_strerror.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=ru#line-30)

Источник: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a168d376a044b0de"></a>
## `ares_threadsafety`

### Аргументы

Без аргументов.

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_threadsafety ( void )
```

Была ли библиотека c-ares построена с потокобезопасностью.

**Результат:** ARES_TRUE, если он создан с потокобезопасностью, ARES_FALSE, если нет.

**Форма вызова [`ares_threadsafety`](../net.lm2#L7102):**

```lm2
net\dns\cares\ares_threadsafety()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [ares_threads.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-415) · [ares_threads.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-497)

Источник: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `maxtv` | `@struct_timeval` | Предельный интервал ожидания вызывающей стороны, ограничивающий следующий тайм-аут резолвера. † |
| `tv` | `@struct_timeval` | Место записи timeval с вычисленным интервалом ожидания резолвера. † |

**Тип результата LMX:** `@struct_timeval`.

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Нативный результат:** `struct timeval *`.

**Форма вызова [`ares_timeout`](../net.lm2#L6767):**

```lm2
net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_timeout.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=ru#line-146)

Источник: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `version` | `@int` | Принимает числовой идентификатор версии c-ares. † |

**Тип результата LMX:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ares_version`](../net.lm2#L7344):**

```lm2
net\dns\cares\ares_version(input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ares_version.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=ru#line-29)

Источник: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)
