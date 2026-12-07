# network_extra:cares — справка по методам

Закреплённая версия исходников: `1.34.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

ares_cancel() отменяет все текущие запросы/решения, которые могут происходить на данном канале. Он не убивает канал, используйте для этого ares_destroy().

**Native result:** `void`.

**Форма вызова [`ares_cancel`](../net.lm2#L5771):**

```lm2
net\dns\cares\ares_cancel(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `dnsclass` | `int` | — |
| `type` | `int` | — |
| `id` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | — |
| `rd` | `int` | — |
| `buf` | `c.lmx_network_extra_cares_unsigned_char_bb33d2b1df` | — |
| `buflen` | `@int` | — |
| `max_udp_size` | `int` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_create_query ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen , int max_udp_size )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова `ares_create_query`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_792ff55d21c6ae27"></a>
## `ares_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |

```c
CARES_EXTERN void ares_destroy ( ares_channel_t * channel )
```

**Native result:** `void`.

**Форма вызова [`ares_destroy`](../net.lm2#L5776):**

```lm2
net\dns\cares\ares_destroy(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091731932eef1916"></a>
## `ares_destroy_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `options` | `c.lmx_network_extra_cares_struct_ares_options_fcf31e049a` | — |

```c
CARES_EXTERN void ares_destroy_options ( struct ares_options * options )
```

**Native result:** `void`.

**Форма вызова [`ares_destroy_options`](../net.lm2#L4507):**

```lm2
net\dns\cares\ares_destroy_options(input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `c.lmx_network_extra_cares_readonly_struct_ares_addr_82e754e7f0` | [in] правильно заполненная structure адреса |

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

Преобразуйте IP-адрес в format PTR для in-addr.arpa или in6.arpa.

**Результат:** string, представляющая PTR, используйте ares_free_string(), чтобы освободить

**Форма вызова [`ares_dns_addr_to_ptr`](../net.lm2#L4489):**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `@c.ares_dns_class_t` | [out] pointer, передаваемый по ссылке на class записи |
| `str` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] string для преобразования |

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

Преобразовать имя class DNS в виде string в ares_dns_class_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_class_fromstr`](../net.lm2#L5321):**

```lm2
net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `c.ares_dns_class_t` | [in] DNS class |

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

Строковое представление class DNS

**Результат:** string

**Форма вызова [`ares_dns_class_tostr`](../net.lm2#L4255):**

```lm2
net\dns\cares\ares_dns_class_tostr(input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opcode` | `c.ares_dns_opcode_t` | [in] DNS OpCode |

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

Строковое представление DNS OpCode

**Результат:** string

**Форма вызова [`ares_dns_opcode_tostr`](../net.lm2#L4267):**

```lm2
net\dns\cares\ares_dns_opcode_tostr(input_opcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] Опция Ключ/parameter |

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть наилучшее соответствие datatype для интерпретации record parameter.

**Результат:** datatype

**Форма вызова [`ares_dns_opt_get_datatype`](../net.lm2#L4564):**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] Опция Ключ/parameter |

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть имя, если опция известна.

**Результат:** имя или NULL, если неизвестно.

**Форма вызова [`ares_dns_opt_get_name`](../net.lm2#L4578):**

```lm2
net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | [in] pointer на byte, подлежащие анализу |
| `buf_len` | `size_t` | [in] Длина предоставленного буфера |
| `flags` | `unsigned` | [in] flag, определяющие способ анализа сообщения. |
| `dnsrec` | `@@c.ares_dns_record_t` | [out] pointer, передаваемый по ссылке для нового object record DNS, который должен быть вызван вызывающим object с помощью ares_dns_record_destroy(). |

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

Разберите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_parse`](../net.lm2#L4928):**

```lm2
net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] ASCII строковая форма IP-адреса |
| `addr` | `c.lmx_network_extra_cares_struct_ares_addr_b0434f025b` | [in,out] Необходимо установить member "family" на один из входов AF_UNSPEC, AF_INET, AF_INET6 on. |
| `out_len` | `@size_t` | [out] Длина адреса в двоичной форме |

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

Преобразуйте любой действительный IP-адрес (ipv4 или ipv6) в структуру ares_addr и верните начальный pointer адреса сетевого byte order и длину адреса (4 или 16).

**Результат:** pointer на начало двоичного адреса или NULL в случае ошибки.

**Форма вызова [`ares_dns_pton`](../net.lm2#L4873):**

```lm2
net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rcode` | `c.ares_dns_rcode_t` | [in] Код ответа для конвертации |

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

Преобразование кода ответа DNS в виде string в ares_dns_rcode_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rcode_tostr`](../net.lm2#L4279):**

```lm2
net\dns\cares\ares_dns_rcode_tostr(input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qtype` | `@c.ares_dns_rec_type_t` | [out] pointer, передаваемый по ссылке на type записи записи |
| `str` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] string для преобразования |

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

Преобразование type record DNS в виде string в ares_dns_rec_type_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rec_type_fromstr`](../net.lm2#L5335):**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `c.ares_dns_rec_type_t` | [in] DNS type record |

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

Строковое представление type record DNS

**Результат:** string

**Форма вызова [`ares_dns_rec_type_tostr`](../net.lm2#L4291):**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@@c.ares_dns_record_t` | [out] pointer, передаваемый по ссылке для вновь выделенного object record.  Вызывающий object должен вызвать ares_dns_record_destroy(). |
| `id` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] DNS Запрос ID.  При структурировании нового запроса для отправки с помощью ares_send() это значение должно быть равно нулю. |
| `flags` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] DNS flag из \ares_dns_flags_t |
| `opcode` | `c.ares_dns_opcode_t` | [in] DNS OpCode (обычно ARES_OPCODE_QUERY) |
| `rcode` | `c.ares_dns_rcode_t` | [in] DNS RCode |

```c
CARES_EXTERN ares_status_t ares_dns_record_create ( ares_dns_record_t * * dnsrec , unsigned short id , unsigned short flags , ares_dns_opcode_t opcode , ares_dns_rcode_t rcode )
```

Создайте новый object record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_create`](../net.lm2#L5665):**

```lm2
net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

Уничтожить object record DNS.

**Native result:** `void`.

**Форма вызова [`ares_dns_record_destroy`](../net.lm2#L5791):**

```lm2
net\dns\cares\ares_dns_record_destroy(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] pointer на инициализированный и заполненный object record DNS. |

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

Дублируйте полное сообщение DNS. При этом не копируются внутренние элементы (например, возможность уменьшения ttl).

**Результат:** дублированный object record DNS или NULL из-за нехватки memory.

**Форма вызова [`ares_dns_record_duplicate`](../net.lm2#L4421):**

```lm2
net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

Получите flag record DNS.

**Результат:** Один или несколько \ares_dns_flags_t

**Форма вызова [`ares_dns_record_get_flags`](../net.lm2#L4403):**

```lm2
net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

Получите запрос DNS ID

**Результат:** DNS идентификатор запроса

**Форма вызова [`ares_dns_record_get_id`](../net.lm2#L4410):**

```lm2
net\dns\cares\ares_dns_record_get_id(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

Получить OpCode record DNS.

**Результат:** код операции

**Форма вызова [`ares_dns_record_get_opcode`](../net.lm2#L4381):**

```lm2
net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

Получить RCode record DNS

**Результат:** rcode

**Форма вызова [`ares_dns_record_get_rcode`](../net.lm2#L4392):**

```lm2
net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] Имя/имя хоста запроса |
| `qtype` | `c.ares_dns_rec_type_t` | [in] type запроса |
| `qclass` | `c.ares_dns_class_t` | [in] class запроса (обычно ARES_CLASS_IN) |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

Добавьте запрос к record DNS. Обычно record содержит только запрос 1. Большинство серверов DNS отклоняют запросы, содержащие более 1 вопросов.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_add`](../net.lm2#L5385):**

```lm2
net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

Получите количество запросов в record DNS.

**Результат:** количество запросов

**Форма вызова [`ares_dns_record_query_cnt`](../net.lm2#L4432):**

```lm2
net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index запроса |
| `name` | `c.lmx_network_extra_cares_readonly_char_f1b58f7c06` | [out] Опционально.  Возвращает имя, при необходимости может передаваться NULL. Этот pointer станет недействительным при любом вызове ares_dns_record_query_set_name(). |
| `qtype` | `@c.ares_dns_rec_type_t` | [out] Опционально.  Возвращает type record, может передаваться NULL. |
| `qclass` | `@c.ares_dns_class_t` | [out] Опционально.  Возвращает class, может передавать NULL. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

Получите данные о запросе по предоставленному index.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_get`](../net.lm2#L4644):**

```lm2
net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] Имя для замены. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

Замените название вопроса на новое. Это можно использовать при выполнении поиска с псевдонимами.

Обратите внимание, что это сделает недействительным pointer имени, возвращаемый функцией ares_dns_record_query_get().

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_name`](../net.lm2#L5432):**

```lm2
net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `qtype` | `c.ares_dns_rec_type_t` | [in] type record для использования в качестве замены. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_type ( ares_dns_record_t * dnsrec , size_t idx , ares_dns_rec_type_t qtype )
```

Замените type вопроса другим type. Это можно использовать, когда необходимо запросить более одного class адресов (например, A и AAAA).

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_type`](../net.lm2#L5416):**

```lm2
net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr_out` | `@@c.ares_dns_rr_t` | [out] pointer на созданную record ресурса.  Этот pointer принадлежит самой record DNS, он доступен только для облегчения добавления field, специфичных для RR. |
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `c.ares_dns_section_t` | [in] Раздел для добавления record ресурса. |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] Имя record ресурса/имя хоста |
| `type` | `c.ares_dns_rec_type_t` | [in] type record |
| `rclass` | `c.ares_dns_class_t` | [in] class |
| `ttl` | `unsigned` | [in] TTL |

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

Добавьте record ресурса в record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_rr_add`](../net.lm2#L5690):**

```lm2
net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |
| `sect` | `c.ares_dns_section_t` | [in] Раздел.  ARES_SECTION_ANSWER используется чаще всего. |

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

Получите количество record ресурсов в соответствующем разделе.

**Результат:** количество record ресурсов.

**Форма вызова [`ares_dns_record_rr_cnt`](../net.lm2#L4658):**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `c.ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_del ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Удалить record ресурса на основе раздела и index

**Результат:** ARES_SUCCESS в случае успеха, в противном случае — error code.

**Форма вызова [`ares_dns_record_rr_del`](../net.lm2#L5351):**

```lm2
net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `c.ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN ares_dns_rr_t * ares_dns_record_rr_get ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите доступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае — записываемый pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get`](../net.lm2#L5366):**

```lm2
net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] Инициализированный object record |
| `sect` | `c.ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите недоступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае константный pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get_const`](../net.lm2#L4674):**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@c.ares_dns_record_t` | [in] Инициализированный object record |
| `id` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] DNS Идентификатор запроса |

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

Перезаписать идентификатор запроса DNS.

**Результат:** ARES_TRUE в случае успеха, ARES_FALSE в случае ошибки использования.

**Форма вызова [`ares_dns_record_set_id`](../net.lm2#L5399):**

```lm2
net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Добавьте данные значения двоичного array (ABINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение будет добавлено как последний элемент array.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_add_abin`](../net.lm2#L5517):**

```lm2
net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index для удаления |

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx )
```

Удалить данные значения двоичного array (ABINP) для указанной record ресурса и ключа по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение в index будет удалено.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_del_abin`](../net.lm2#L5599):**

```lm2
net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] Идентификатор ключа record опции. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_opt_byid ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt )
```

Удалите опцию для RR по идентификатору.

**Результат:** ARES_SUCCESS, если удален, ARES_ENOTFOUND, если не найден.

**Форма вызова [`ares_dns_rr_del_opt_byid`](../net.lm2#L5482):**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index значения для получения |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

Получите pointer на данные двоичного array по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Если ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину. Если вы хотите объединить все элементы array, вместо этого можно использовать ares_dns_rr_get_bin().

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_abin`](../net.lm2#L4856):**

```lm2
net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите счетчик array сохраненных двоичных значений. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP.

**Результат:** количество значений

**Форма вызова [`ares_dns_rr_get_abin_cnt`](../net.lm2#L4794):**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv4. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** pointer на адрес ipv4 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr`](../net.lm2#L4754):**

```lm2
net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv6. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** pointer на адрес ipv6 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr6`](../net.lm2#L4741):**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

Получите pointer на двоичные данные. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP,  или ARES_DATATYPE_ABINP. Если BINP или ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину.

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_bin`](../net.lm2#L4713):**

```lm2
net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

Получить class record ресурса

**Результат:** class

**Форма вызова [`ares_dns_rr_get_class`](../net.lm2#L4444):**

```lm2
net\dns\cares\ares_dns_rr_get_class(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `c.ares_dns_rec_type_t` | [in] type record |
| `cnt` | `@size_t` | [out] Количество возвращенных ключей |

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

Получите список ключей record ресурсов, которые можно установить или получить для type record ресурса.

**Результат:** array ключей, связанных с record ресурса

**Форма вызова [`ares_dns_rr_get_keys`](../net.lm2#L4549):**

```lm2
net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

Получить имя/имя хоста record ресурса

**Результат:** Имя

**Форма вызова [`ares_dns_rr_get_name`](../net.lm2#L4466):**

```lm2
net\dns\cares\ares_dns_rr_get_name(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index record опциона |
| `val` | `c.lmx_network_extra_cares_readonly_unsigned_char_713db2b324` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений.  Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

Получите опцию RR по index.

**Результат:** Ключ/идентификатор опции в случае успеха, 65535 в случае неправильного использования.

**Форма вызова [`ares_dns_rr_get_opt`](../net.lm2#L4836):**

```lm2
net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] Идентификатор ключа record опции (это не index). |
| `val` | `c.lmx_network_extra_cares_readonly_unsigned_char_713db2b324` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений. Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

Получите опцию для RR по ключу/идентификатору опции.

**Результат:** ARES_TRUE при успехе, ARES_FALSE при неправильном использовании.

**Форма вызова [`ares_dns_rr_get_opt_byid`](../net.lm2#L4695):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите количество опций, сохраненных для RR.

**Результат:** count или 0, если нет.

**Форма вызова [`ares_dns_rr_get_opt_cnt`](../net.lm2#L4802):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить pointer на string. Может использоваться только с ключами с datatype ARES_DATATYPE_STR и ARES_DATATYPE_NAME.

**Результат:** string pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_str`](../net.lm2#L4728):**

```lm2
net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

Получите record ресурса TTL.

**Результат:** TTL

**Форма вызова [`ares_dns_rr_get_ttl`](../net.lm2#L4477):**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

Получить type record ресурса

**Результат:** type

**Форма вызова [`ares_dns_rr_get_type`](../net.lm2#L4455):**

```lm2
net\dns\cares\ares_dns_rr_get_type(input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите 16-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** 16-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u16`](../net.lm2#L4780):**

```lm2
net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 32-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** 32-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u32`](../net.lm2#L4815):**

```lm2
net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `c.lmx_network_extra_cares_readonly_ares_dns_rr_t_4739b7967f` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 8-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** 8-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u8`](../net.lm2#L4767):**

```lm2
net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.ares_dns_rr_key_t` | [in] Ключ record ресурса |

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

Получите datatype, связанный с ключом record ресурса.

**Результат:** datatype

**Форма вызова [`ares_dns_rr_key_datatype`](../net.lm2#L4303):**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.ares_dns_rr_key_t` | [in] Ключ record ресурса |

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

Получите type record ресурса DNS, связанный с ключом record ресурса.

**Результат:** DNS type record ресурса

**Форма вызова [`ares_dns_rr_key_to_rec_type`](../net.lm2#L4314):**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ресурсный parameter record |

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

Строковое представление parameter record ресурса DNS

**Результат:** string

**Форма вызова [`ares_dns_rr_key_tostr`](../net.lm2#L4325):**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `c.lmx_network_extra_cares_readonly_struct_in_addr_8fe8aed042` | [in] pointer на адрес ipv4, который нужно использовать. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

Установите datatype адреса ipv4 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr`](../net.lm2#L5466):**

```lm2
net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `c.lmx_network_extra_cares_readonly_struct_ares_in6_addr_daf675fa51` | [in] pointer на IPv6-адрес, который нужно использовать. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

Установите datatype адреса ipv6 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr6`](../net.lm2#L5565):**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Установите двоичные данные (BIN или BINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN или ARES_DATATYPE_BINP.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_bin`](../net.lm2#L5528):**

```lm2
net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] Идентификатор ключа record опции. |
| `val` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | [out] Опционально. Значение, которое можно связать с опцией. |
| `val_len` | `size_t` | [out] Длина переданного значения. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

Установите опцию для RR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_opt`](../net.lm2#L5548):**

```lm2
net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] pointer на string, которую необходимо установить. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

Установите строковые данные для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_STR или ARES_DATATYPE_NAME.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_str`](../net.lm2#L5582):**

```lm2
net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | [in] 16-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u16 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short val )
```

Установите 16-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u16`](../net.lm2#L5498):**

```lm2
net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `unsigned` | [in] 32-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u32 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned int val )
```

Установите 32-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u32`](../net.lm2#L5616):**

```lm2
net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@c.ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `c.ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `c.lmx_network_extra_cares_unsigned_char_5b6777e0c4` | [in] 8-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u8 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned char val )
```

Установите 8-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u8`](../net.lm2#L5449):**

```lm2
net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `section` | `c.ares_dns_section_t` | Раздел [in] |

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

Строковое представление раздела record ресурса DNS

**Результат:** string

**Форма вызова [`ares_dns_section_tostr`](../net.lm2#L4337):**

```lm2
net\dns\cares\ares_dns_section_tostr(input_section)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] pointer на инициализированный и заполненный object record DNS. |
| `buf` | `c.lmx_network_extra_cares_unsigned_char_bb33d2b1df` | [out] pointer, передаваемый по ссылке, который необходимо заполнить сообщением DNS.  Вызывающий объект должен вызвать ares_free_string(). |
| `buf_len` | `@size_t` | [out] Длина возвращенного buffer, содержащего сообщение DNS. |

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

Напишите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_write`](../net.lm2#L4623):**

```lm2
net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@@c.ares_channel_t` | — |
| `src` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

ares_dup() дублирует handle канала со всеми его параметрами и возвращает новый handle канала.

**Native result:** `int`.

**Форма вызова [`ares_dup`](../net.lm2#L5629):**

```lm2
net\dns\cares\ares_dup(input_dest input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `s` | `@@char` | — |
| `enclen` | `@c.long` | — |

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Native result:** `int`.

**Форма вызова [`ares_expand_name`](../net.lm2#L4909):**

```lm2
net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `s` | `c.lmx_network_extra_cares_unsigned_char_bb33d2b1df` | — |
| `enclen` | `@c.long` | — |

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Native result:** `int`.

**Форма вызова [`ares_expand_string`](../net.lm2#L4891):**

```lm2
net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `read_fds` | `@c.fd_set` | — |
| `write_fds` | `@c.fd_set` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_fds`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dataptr` | `@` | — |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

* ares_free_data() — внешняя function API. * * Эта function должна использоваться приложением для освобождения memory данных, * которая была выделена внутри некоторой function c-ares и для которой pointer * уже был возвращен вызывающему приложению. Список * function c-ares, возвращающих pointer, которые необходимо освободить с помощью этой * function: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

**Native result:** `void`.

**Форма вызова [`ares_free_data`](../net.lm2#L5734):**

```lm2
net\dns\cares\ares_free_data(input_dataptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)


<a id="method-capi_68fdf2dc52c98222"></a>
## `ares_free_hostent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `host` | `c.lmx_network_extra_cares_struct_hostent_e2738080c6` | — |

```c
CARES_EXTERN void ares_free_hostent ( struct hostent * host )
```

**Native result:** `void`.

**Форма вызова [`ares_free_hostent`](../net.lm2#L4516):**

```lm2
net\dns\cares\ares_free_hostent(input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c49114d93684ea26"></a>
## `ares_free_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@` | — |

```c
CARES_EXTERN void ares_free_string ( void * str )
```

**Native result:** `void`.

**Форма вызова [`ares_free_string`](../net.lm2#L5742):**

```lm2
net\dns\cares\ares_free_string(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f018e78b7c0d450"></a>
## `ares_freeaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ai` | `c.lmx_network_extra_cares_struct_ares_addrinfo_e9d0f588d7` | — |

```c
CARES_EXTERN void ares_freeaddrinfo ( struct ares_addrinfo * ai )
```

**Native result:** `void`.

**Форма вызова [`ares_freeaddrinfo`](../net.lm2#L4498):**

```lm2
net\dns\cares\ares_freeaddrinfo(input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `servers` | `c.lmx_network_extra_cares_struct_ares_addr_node_179658917b` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Native result:** `char *`.

**Форма вызова [`ares_get_servers_csv`](../net.lm2#L4357):**

```lm2
net\dns\cares\ares_get_servers_csv(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `servers` | `c.lmx_network_extra_cares_struct_ares_addr_port_node_0b45f2752b` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `node` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `service` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `hints` | `c.lmx_network_extra_cares_readonly_struct_ares_addrinfo_hints_6f65a56872` | — |
| `callback` | `c.ares_addrinfo_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова [`ares_getaddrinfo`](../net.lm2#L5169):**

```lm2
net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `addr` | `c.lmx_network_extra_cares_readonly_void_28c9004bd2` | — |
| `addrlen` | `int` | — |
| `family` | `int` | — |
| `callback` | `c.ares_host_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова [`ares_gethostbyaddr`](../net.lm2#L5279):**

```lm2
net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `family` | `int` | — |
| `callback` | `c.ares_host_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Форма вызова `ares_gethostbyname`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `family` | `int` | — |
| `host` | `c.lmx_network_extra_cares_struct_hostent_3866dc66e1` | — |

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Native result:** `int`.

**Форма вызова [`ares_gethostbyname_file`](../net.lm2#L5125):**

```lm2
net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `sa` | `c.lmx_network_extra_cares_readonly_struct_sockaddr_147d10d84f` | — |
| `salen` | `c.ares_socklen_t` | — |
| `flags` | `int` | — |
| `callback` | `c.ares_nameinfo_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова [`ares_getnameinfo`](../net.lm2#L5248):**

```lm2
net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `socks` | `@c.ares_socket_t` | — |
| `numsocks` | `int` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_getsock`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | — |
| `src` | `c.lmx_network_extra_cares_readonly_void_28c9004bd2` | — |
| `dst` | `@char` | — |
| `size` | `c.ares_socklen_t` | — |

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

char * inet_ntop(af, src, dst, size) преобразует адрес сетевого format в format представления.

**Результат:** pointer на адрес format представления («dst») или NULL (см. номер ошибки).
автор:
Пол Викси, 1996.

**Форма вызова [`ares_inet_ntop`](../net.lm2#L4965):**

```lm2
net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | — |
| `src` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `dst` | `@` | — |

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

int inet_pton(af, src, dst) преобразует адрес (не сеть) из представления в сетевой format, например POSIX inet_pton(). Длина префикса "/bits" обозначает префикс, а не адрес (RFC 4291 раздел 2.3 по сравнению с текстовыми формами адреса из раздела 2.2), и отклоняется; В случае успеха dst всегда записывается полностью (4 byte для AF_INET, 16 byte для AF_INET6). Для сети с длиной префикса используйте ares_inet_net_pton().

**Результат:** 1 в случае успеха, 0, если src не является допустимым адресом для af (как это делает POSIX
inet_pton()  для любого неразбираемого ввода), или -1 с errno, установленным в EAFNOSUPPORT, если af не поддерживается.

**Форма вызова [`ares_inet_pton`](../net.lm2#L4947):**

```lm2
net\dns\cares\ares_inet_pton(input_af input_src input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@c.ares_channel_t` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

Из бионических источников

**Native result:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Форма вызова `ares_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@c.ares_channel_t` | — |
| `options` | `c.lmx_network_extra_cares_readonly_struct_ares_options_c3490ee41c` | — |
| `optmask` | `int` | — |

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Native result:** `int`.

**Форма вызова [`ares_init_options`](../net.lm2#L5643):**

```lm2
net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8addecd50cc7713"></a>
## `ares_library_android_initialized`

### Аргументы

Без аргументов.

```c
CARES_EXTERN int ares_library_android_initialized ( void )
```

**Native result:** `int`.

**Форма вызова [`ares_library_android_initialized`](../net.lm2#L5709):**

```lm2
net\dns\cares\ares_library_android_initialized()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d80d92fb038d9e2e"></a>
## `ares_library_cleanup`

### Аргументы

Без аргументов.

```c
CARES_EXTERN void ares_library_cleanup ( void )
```

**Native result:** `void`.

**Форма вызова [`ares_library_cleanup`](../net.lm2#L5721):**

```lm2
net\dns\cares\ares_library_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a55036aae11e3df"></a>
## `ares_library_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | — |

```c
CARES_EXTERN int ares_library_init ( int flags )
```

**Native result:** `int`.

**Форма вызова [`ares_library_init`](../net.lm2#L4535):**

```lm2
net\dns\cares\ares_library_init(input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6baf33201308c6cb"></a>
## `ares_library_init_android`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connectivity_manager` | `c.jobject` | — |

```c
CARES_EXTERN int ares_library_init_android ( jobject connectivity_manager )
```

**Native result:** `int`.

**Форма вызова [`ares_library_init_android`](../net.lm2#L4347):**

```lm2
net\dns\cares\ares_library_init_android(input_connectivity_manager)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_698a5eec775b2fb5"></a>
## `ares_library_init_jvm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jvm` | `@c.JavaVM` | — |

```c
CARES_EXTERN void ares_library_init_jvm ( JavaVM * jvm )
```

**Native result:** `void`.

**Форма вызова [`ares_library_init_jvm`](../net.lm2#L5751):**

```lm2
net\dns\cares\ares_library_init_jvm(input_jvm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc92568cc42f1100"></a>
## `ares_library_init_mem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | — |
| `amalloc` | `c.lmx_network_extra_cares_void_size_t_size_b9b8e22604` | — |
| `afree` | `c.lmx_network_extra_cares_void_void_ptr_b417d82a98` | — |
| `arealloc` | `c.lmx_network_extra_cares_void_void_ptr_size_t_size_d3d666ed29` | — |

```c
CARES_EXTERN int ares_library_init_mem ( int flags , void * ( * amalloc ) ( size_t size ) , void ( * afree ) ( void * ptr ) , void * ( * arealloc ) ( void * ptr , size_t size ) )
```

**Native result:** `int`.

**Форма вызова [`ares_library_init_mem`](../net.lm2#L4981):**

```lm2
net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd8b686efdaccac9"></a>
## `ares_library_initialized`

### Аргументы

Без аргументов.

```c
CARES_EXTERN int ares_library_initialized ( void )
```

**Native result:** `int`.

**Форма вызова [`ares_library_initialized`](../net.lm2#L5714):**

```lm2
net\dns\cares\ares_library_initialized()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `dnsclass` | `int` | — |
| `type` | `int` | — |
| `id` | `c.lmx_network_extra_cares_unsigned_short_e93dc31bc6` | — |
| `rd` | `int` | — |
| `buf` | `c.lmx_network_extra_cares_unsigned_char_bb33d2b1df` | — |
| `buflen` | `@int` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_mkquery ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова `ares_mkquery`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `host` | `c.lmx_network_extra_cares_struct_hostent_3866dc66e1` | — |
| `addrttls` | `c.lmx_network_extra_cares_struct_ares_addrttl_6774534a4f` | — |
| `naddrttls` | `@int` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

* Анализируем buffer, начиная с *abuf и длиной alen byte, * ранее полученный в результате вызова ares_search. Поместите результаты в *host, если оно не равно нулю. * Кроме того, если значение addrttls не равно null, поместите в этот array до *naddrttls IPv4-address вместе с * их TTL и задайте для *naddrttls количество address, * записанных таким образом.

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_a_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `host` | `c.lmx_network_extra_cares_struct_hostent_3866dc66e1` | — |
| `addrttls` | `c.lmx_network_extra_cares_struct_ares_addr6ttl_817827b6d4` | — |
| `naddrttls` | `@int` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_aaaa_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addr6ttl * addrttls , int * naddrttls )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_aaaa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `caa_out` | `c.lmx_network_extra_cares_struct_ares_caa_reply_a116d03c82` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_caa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `mx_out` | `c.lmx_network_extra_cares_struct_ares_mx_reply_f321356f68` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_mx_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `naptr_out` | `c.lmx_network_extra_cares_struct_ares_naptr_reply_d93b3332fc` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_naptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `host` | `c.lmx_network_extra_cares_struct_hostent_3866dc66e1` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ns_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `addr` | `c.lmx_network_extra_cares_readonly_void_28c9004bd2` | — |
| `addrlen` | `int` | — |
| `family` | `int` | — |
| `host` | `c.lmx_network_extra_cares_struct_hostent_3866dc66e1` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `soa_out` | `c.lmx_network_extra_cares_struct_ares_soa_reply_0184a09d45` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_soa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `srv_out` | `c.lmx_network_extra_cares_struct_ares_srv_reply_b84645e418` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_srv_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `txt_out` | `c.lmx_network_extra_cares_struct_ares_txt_reply_61982af07f` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `txt_out` | `c.lmx_network_extra_cares_struct_ares_txt_ext_d9cbff769b` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply_ext`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `alen` | `int` | — |
| `uri_out` | `c.lmx_network_extra_cares_struct_ares_uri_reply_a433f1ad81` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_uri_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `read_fds` | `@c.fd_set` | — |
| `write_fds` | `@c.fd_set` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

На проводе произошло что-то интересное, или произошел timeout. Посмотрите, что происходит, и отреагируйте соответствующим образом.

**Native result:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Форма вызова `ares_process`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)


<a id="method-capi_3a37d80311d6830f"></a>
## `ares_process_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `read_fd` | `c.ares_socket_t` | — |
| `write_fd` | `c.ares_socket_t` | — |

```c
CARES_EXTERN void ares_process_fd ( ares_channel_t * channel , ares_socket_t read_fd , ares_socket_t write_fd )
```

**Native result:** `void`.

**Форма вызова [`ares_process_fd`](../net.lm2#L5046):**

```lm2
net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] Инициализированный канал Ares |
| `events` | `c.lmx_network_extra_cares_readonly_ares_fd_events_t_b0ad1c39fe` | [in] array file descriptor с событиями.  Может быть NULL, если нет событий, но может быть timeout для обработки. |
| `nevents` | `size_t` | [in] Количество элементов в array событий.  Может быть 0, если нет событий, но может быть timeout для обработки. |
| `flags` | `unsigned` | [in] flag для изменения поведения команды процесса. |

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

Обработка событий для нескольких file descriptor на основе mask событий, связанной с каждым file descriptor. Рекомендуется вызывать ares_process_fd() несколько раз, поскольку это приведет к срабатыванию дополнительной логики, такой как обработка timeout при каждом вызове.

**Результат:** ARES_ENOMEM при нехватке memory, ARES_EFORMERR при неправильном использовании, в противном случае ARES_SUCCESS

**Форма вызова [`ares_process_fds`](../net.lm2#L5109):**

```lm2
net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)


<a id="method-capi_43e22a64386cf964"></a>
## `ares_process_pending_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |

```c
CARES_EXTERN void ares_process_pending_write ( ares_channel_t * channel )
```

**Native result:** `void`.

**Форма вызова [`ares_process_pending_write`](../net.lm2#L5781):**

```lm2
net\dns\cares\ares_process_pending_write(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `dnsclass` | `int` | — |
| `type` | `int` | — |
| `callback` | `c.ares_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void ares_query ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void`.

**Форма вызова `ares_query`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | [in] Имя запроса |
| `dnsclass` | `c.ares_dns_class_t` | [in] DNS class |
| `type` | `c.ares_dns_rec_type_t` | [in] DNS type record |
| `callback` | `c.ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `c.lmx_network_extra_cares_unsigned_short_72bb1968b1` | [out] Запрос ID |

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Выполните запрос DNS с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_query_dnsrec`](../net.lm2#L5150):**

```lm2
net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | [in] Инициализированный канал Ares |

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

Получите общее количество активных запросов, ожидающих ответов от серверов. Некоторые запросы c-ares могут порождать несколько запросов, например ares_getaddrinfo() при использовании AF_UNSPEC, что будет отражено в этом числе.

**Результат:** Количество активных запросов к серверам

**Форма вызова [`ares_queue_active_queries`](../net.lm2#L4369):**

```lm2
net\dns\cares\ares_queue_active_queries(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] Инициализированный канал Ares |
| `timeout_ms` | `int` | [in] Количество миллисекунд ожидания опустошения queue. -1 для бесконечности. |

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

Блокировать до тех пор, пока не будет получено уведомление о том, что в queue больше нет запросов или пока не истечет указанное timeout.

Должно быть, уже не удерживается lock канала, только публичная function.

**Результат:** ARES_ENOTIMP, если не реализована поддержка потоков, ARES_ETIMEOUT, если истекает запрошенный timeout, ARES_SUCCESS, когда queue пуста.

**Форма вызова [`ares_queue_wait_empty`](../net.lm2#L5294):**

```lm2
net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211) · [ares.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1220)


<a id="method-capi_741974da32c24070"></a>
## `ares_reinit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |

```c
CARES_EXTERN ares_status_t ares_reinit ( ares_channel_t * channel )
```

**Native result:** `ares_status_t`.

**Форма вызова [`ares_reinit`](../net.lm2#L5761):**

```lm2
net\dns\cares\ares_reinit(input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `options` | `c.lmx_network_extra_cares_struct_ares_options_fcf31e049a` | — |
| `optmask` | `@int` | — |

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Native result:** `int`.

**Форма вызова [`ares_save_options`](../net.lm2#L4592):**

```lm2
net\dns\cares\ares_save_options(input_channel input_options input_optmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |
| `dnsclass` | `int` | — |
| `type` | `int` | — |
| `callback` | `c.ares_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

Найдите имя DNS по заданному class и type. Обертка вокруг ares_search_int(), в которой сначала создается record DNS для поиска.

**Native result:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Форма вызова `ares_search`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] pointer на инициализированный и заполненный object record DNS. |
| `callback` | `c.ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

Найдите полное сообщение DNS.

Найдите record DNS. Обертка ares_search_int().

**Результат:** Один из status code c-ares.  Во всех случаях, за исключением ARES_EFORMERR из-за неправильного использования, этот error code также будет отправлен в предоставленный callback.

**Форма вызова [`ares_search_dnsrec`](../net.lm2#L5087):**

```lm2
net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871) · [ares.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L882)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `qbuf` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |
| `qlen` | `int` | — |
| `callback` | `c.ares_callback` | — |
| `arg` | `@` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Форма вызова `ares_send`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `c.lmx_network_extra_cares_readonly_ares_dns_record_t_b7e90a761c` | [in] DNS record для отправки |
| `callback` | `c.ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `c.lmx_network_extra_cares_unsigned_short_72bb1968b1` | [out] Запрос ID |

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Отправьте запрос DNS как ares_dns_record_t с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_send_dnsrec`](../net.lm2#L5067):**

```lm2
net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `local_dev_name` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

local_dev_name должен заканчиваться нулем.

**Native result:** `void`.

**Форма вызова [`ares_set_local_dev`](../net.lm2#L5181):**

```lm2
net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526) · [ares.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L527)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `local_ip` | `unsigned` | — |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

Следующие 3 настраивают локальную binding для исходящего соединения socket. Используйте их для указания источника IP и/или сетевого устройства в многосетевых системах.

**Native result:** `void`.

**Форма вызова [`ares_set_local_ip4`](../net.lm2#L5307):**

```lm2
net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `local_ip6` | `c.lmx_network_extra_cares_readonly_unsigned_char_510c318123` | — |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

local_ip6 должен иметь длину 16 byte.

**Native result:** `void`.

**Форма вызова [`ares_set_local_ip6`](../net.lm2#L5260):**

```lm2
net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522) · [ares.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L523)


<a id="method-capi_95ed920f8fd47384"></a>
## `ares_set_pending_write_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `callback` | `c.ares_pending_write_cb` | — |
| `user_data` | `@` | — |

```c
CARES_EXTERN void ares_set_pending_write_cb ( ares_channel_t * channel , ares_pending_write_cb callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова [`ares_set_pending_write_cb`](../net.lm2#L4994):**

```lm2
net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b75362b8fd7ff0dd"></a>
## `ares_set_server_state_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `callback` | `c.ares_server_state_callback` | — |
| `user_data` | `@` | — |

```c
CARES_EXTERN void ares_set_server_state_callback ( ares_channel_t * channel , ares_server_state_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова [`ares_set_server_state_callback`](../net.lm2#L5007):**

```lm2
net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `servers` | `c.lmx_network_extra_cares_readonly_struct_ares_addr_node_583a79608b` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Форма вызова `ares_set_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `servers` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

format входящей string: хост[:порт][,хост[:порт]]...

Мы все равно продолжим и будем чтить порты

**Native result:** `int`.

**Форма вызова [`ares_set_servers_csv`](../net.lm2#L5193):**

```lm2
net\dns\cares\ares_set_servers_csv(input_channel input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184) · [ares.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1185)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `servers` | `c.lmx_network_extra_cares_readonly_struct_ares_addr_port_node_8f0e779ea3` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Форма вызова `ares_set_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `servers` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Native result:** `int`.

**Форма вызова [`ares_set_servers_ports_csv`](../net.lm2#L5199):**

```lm2
net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fdfc5ebc0e98255"></a>
## `ares_set_socket_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `callback` | `c.ares_sock_create_callback` | — |
| `user_data` | `@` | — |

```c
CARES_EXTERN void ares_set_socket_callback ( ares_channel_t * channel , ares_sock_create_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова [`ares_set_socket_callback`](../net.lm2#L5033):**

```lm2
net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8f5e9ed10e6718d"></a>
## `ares_set_socket_configure_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `callback` | `c.ares_sock_config_callback` | — |
| `user_data` | `@` | — |

```c
CARES_EXTERN void ares_set_socket_configure_callback ( ares_channel_t * channel , ares_sock_config_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова [`ares_set_socket_configure_callback`](../net.lm2#L5020):**

```lm2
net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `funcs` | `c.lmx_network_extra_cares_readonly_struct_ares_socket_functions_995bb39aa2` | — |
| `user_data` | `@` | — |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Форма вызова `ares_set_socket_functions`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | [in] Инициализированный канал c-ares. |
| `funcs` | `c.lmx_network_extra_cares_readonly_struct_ares_socket_functions_ex_6172c24334` | [in] structure, регистрирующая реализации различных function.  См. определение structure. Это будет продублировано и не обязательно должно существовать после жизни этого вызова. |
| `user_data` | `@` | [in] Пользовательские данные, которые будут передаваться при каждом вызове зарегистрированных callback. |

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

Переопределите собственные function socket для OS с помощью предоставленного набора. Можно указать дополнительный преобразователь пользовательских данных, который будет передаваться в каждый зарегистрированный callback. Заменяет ares_set_socket_functions().

**Результат:** ARES_SUCCESS в случае успеха или другой error code, например ARES_EFORMERR, в случае неправильного использования.

**Форма вызова [`ares_set_socket_functions_ex`](../net.lm2#L5229):**

```lm2
net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@c.ares_channel_t` | — |
| `sortstr` | `c.lmx_network_extra_cares_readonly_char_0fe7ee42a3` | — |

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Native result:** `int`.

**Форма вызова [`ares_set_sortlist`](../net.lm2#L5210):**

```lm2
net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `int` | — |

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Native result:** `const char *`.

**Форма вызова [`ares_strerror`](../net.lm2#L4526):**

```lm2
net\dns\cares\ares_strerror(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a168d376a044b0de"></a>
## `ares_threadsafety`

### Аргументы

Без аргументов.

```c
CARES_EXTERN ares_bool_t ares_threadsafety ( void )
```

Была ли библиотека c-ares построена с потокобезопасностью.

**Результат:** ARES_TRUE, если он создан с потокобезопасностью, ARES_FALSE, если нет.

**Форма вызова [`ares_threadsafety`](../net.lm2#L5701):**

```lm2
net\dns\cares\ares_threadsafety()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `c.lmx_network_extra_cares_readonly_ares_channel_t_f8a8932e90` | — |
| `maxtv` | `c.lmx_network_extra_cares_struct_timeval_500b8cbee9` | — |
| `tv` | `c.lmx_network_extra_cares_struct_timeval_500b8cbee9` | — |

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Native result:** `struct timeval *`.

**Форма вызова [`ares_timeout`](../net.lm2#L4606):**

```lm2
net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `version` | `@int` | — |

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Native result:** `const char *`.

**Форма вызова [`ares_version`](../net.lm2#L5801):**

```lm2
net\dns\cares\ares_version(input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
