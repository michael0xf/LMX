# network_extra:cares — справка по методам

Закреплённая версия исходников: `1.34.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

ares_cancel() отменяет все текущие запросы/решения, которые могут происходить на данном канале. Он не убивает канал, используйте для этого ares_destroy().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_cancel(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `dnsclass` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `id` | `unsigned short` | Параметр исходного C-объявления. |
| `rd` | `int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char * *` | Параметр исходного C-объявления. |
| `buflen` | `int *` | Параметр исходного C-объявления. |
| `max_udp_size` | `int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_create_query ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen , int max_udp_size )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_792ff55d21c6ae27"></a>
## `ares_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_destroy ( ares_channel_t * channel )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_destroy(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_091731932eef1916"></a>
## `ares_destroy_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `struct ares_options *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_destroy_options ( struct ares_options * options )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_destroy_options(options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const struct ares_addr *` | [in] правильно заполненная structure адреса |

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

Преобразуйте IP-адрес в format PTR для in-addr.arpa или in6.arpa.

**Результат:** string, представляющая PTR, используйте ares_free_string(), чтобы освободить

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `qclass` | `ares_dns_class_t *` | [out] pointer, передаваемый по ссылке на class записи |
| `str` | `const char *` | [in] string для преобразования |

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

Преобразовать имя class DNS в виде string в ares_dns_class_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_class_fromstr(qclass := input_qclass; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `qclass` | `ares_dns_class_t` | [in] DNS class |

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

Строковое представление class DNS

**Результат:** string

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_class_tostr(qclass := input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode |

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

Строковое представление DNS OpCode

**Результат:** string

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_opcode_tostr(opcode := input_opcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `unsigned short` | [in] Опция Ключ/parameter |

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть наилучшее соответствие datatype для интерпретации record parameter.

**Результат:** datatype

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(key := input_key; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `unsigned short` | [in] Опция Ключ/parameter |

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть имя, если опция известна.

**Результат:** имя или NULL, если неизвестно.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_opt_get_name(key := input_key; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const unsigned char *` | [in] pointer на byte, подлежащие анализу |
| `buf_len` | `size_t` | [in] Длина предоставленного буфера |
| `flags` | `unsigned int` | [in] flag, определяющие способ анализа сообщения. |
| `dnsrec` | `ares_dns_record_t * *` | [out] pointer, передаваемый по ссылке для нового object record DNS, который должен быть вызван вызывающим object с помощью ares_dns_record_destroy(). |

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

Разберите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_parse(buf := input_buf; buf_len := input_buf_len; flags := input_flags; dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ipaddr` | `const char *` | [in] ASCII строковая форма IP-адреса |
| `addr` | `struct ares_addr *` | [in,out] Необходимо установить member "family" на один из входов AF_UNSPEC, AF_INET, AF_INET6 on. |
| `out_len` | `size_t *` | [out] Длина адреса в двоичной форме |

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

Преобразуйте любой действительный IP-адрес (ipv4 или ipv6) в структуру ares_addr и верните начальный pointer адреса сетевого byte order и длину адреса (4 или 16).

**Результат:** pointer на начало двоичного адреса или NULL в случае ошибки.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_pton(ipaddr := input_ipaddr; addr := input_addr; out_len := input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rcode` | `ares_dns_rcode_t` | [in] Код ответа для конвертации |

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

Преобразование кода ответа DNS в виде string в ares_dns_rcode_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rcode_tostr(rcode := input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `qtype` | `ares_dns_rec_type_t *` | [out] pointer, передаваемый по ссылке на type записи записи |
| `str` | `const char *` | [in] string для преобразования |

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

Преобразование type record DNS в виде string в ares_dns_rec_type_t.

**Результат:** ARES_TRUE об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(qtype := input_qtype; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

Строковое представление type record DNS

**Результат:** string

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t * *` | [out] pointer, передаваемый по ссылке для вновь выделенного object record.  Вызывающий object должен вызвать ares_dns_record_destroy(). |
| `id` | `unsigned short` | [in] DNS Запрос ID.  При структурировании нового запроса для отправки с помощью ares_send() это значение должно быть равно нулю. |
| `flags` | `unsigned short` | [in] DNS flag из \ares_dns_flags_t |
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode (обычно ARES_OPCODE_QUERY) |
| `rcode` | `ares_dns_rcode_t` | [in] DNS RCode |

```c
CARES_EXTERN ares_status_t ares_dns_record_create ( ares_dns_record_t * * dnsrec , unsigned short id , unsigned short flags , ares_dns_opcode_t opcode , ares_dns_rcode_t rcode )
```

Создайте новый object record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_create(dnsrec := input_dnsrec; id := input_id; flags := input_flags; opcode := input_opcode; rcode := input_rcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

Уничтожить object record DNS.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_destroy(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] pointer на инициализированный и заполненный object record DNS. |

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

Дублируйте полное сообщение DNS. При этом не копируются внутренние элементы (например, возможность уменьшения ttl).

**Результат:** дублированный object record DNS или NULL из-за нехватки memory.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_duplicate(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

Получите flag record DNS.

**Результат:** Один или несколько \ares_dns_flags_t

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_get_flags(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

Получите запрос DNS ID

**Результат:** DNS идентификатор запроса

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_get_id(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

Получить OpCode record DNS.

**Результат:** код операции

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_get_opcode(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

Получить RCode record DNS

**Результат:** rcode

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_get_rcode(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `name` | `const char *` | [in] Имя/имя хоста запроса |
| `qtype` | `ares_dns_rec_type_t` | [in] type запроса |
| `qclass` | `ares_dns_class_t` | [in] class запроса (обычно ARES_CLASS_IN) |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

Добавьте запрос к record DNS. Обычно record содержит только запрос 1. Большинство серверов DNS отклоняют запросы, содержащие более 1 вопросов.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_query_add(dnsrec := input_dnsrec; name := input_name; qtype := input_qtype; qclass := input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

Получите количество запросов в record DNS.

**Результат:** количество запросов

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_query_cnt(dnsrec := input_dnsrec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index запроса |
| `name` | `const char * *` | [out] Опционально.  Возвращает имя, при необходимости может передаваться NULL. Этот pointer станет недействительным при любом вызове ares_dns_record_query_set_name(). |
| `qtype` | `ares_dns_rec_type_t *` | [out] Опционально.  Возвращает type record, может передаваться NULL. |
| `qclass` | `ares_dns_class_t *` | [out] Опционально.  Возвращает class, может передавать NULL. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

Получите данные о запросе по предоставленному index.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_query_get(dnsrec := input_dnsrec; idx := input_idx; name := input_name; qtype := input_qtype; qclass := input_qclass)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `name` | `const char *` | [in] Имя для замены. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

Замените название вопроса на новое. Это можно использовать при выполнении поиска с псевдонимами.

Обратите внимание, что это сделает недействительным pointer имени, возвращаемый функцией ares_dns_record_query_get().

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_query_set_name(dnsrec := input_dnsrec; idx := input_idx; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `qtype` | `ares_dns_rec_type_t` | [in] type record для использования в качестве замены. |

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_type ( ares_dns_record_t * dnsrec , size_t idx , ares_dns_rec_type_t qtype )
```

Замените type вопроса другим type. Это можно использовать, когда необходимо запросить более одного class адресов (например, A и AAAA).

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_query_set_type(dnsrec := input_dnsrec; idx := input_idx; qtype := input_qtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rr_out` | `ares_dns_rr_t * *` | [out] pointer на созданную record ресурса.  Этот pointer принадлежит самой record DNS, он доступен только для облегчения добавления field, специфичных для RR. |
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для добавления record ресурса. |
| `name` | `const char *` | [in] Имя record ресурса/имя хоста |
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `rclass` | `ares_dns_class_t` | [in] class |
| `ttl` | `unsigned int` | [in] TTL |

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

Добавьте record ресурса в record DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_rr_add(rr_out := input_rr_out; dnsrec := input_dnsrec; sect := input_sect; name := input_name; type := input_type; rclass := input_rclass; ttl := input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел.  ARES_SECTION_ANSWER используется чаще всего. |

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

Получите количество record ресурсов в соответствующем разделе.

**Результат:** количество record ресурсов.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(dnsrec := input_dnsrec; sect := input_sect)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_del ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Удалить record ресурса на основе раздела и index

**Результат:** ARES_SUCCESS в случае успеха, в противном случае — error code.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_rr_del(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN ares_dns_rr_t * ares_dns_record_rr_get ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите доступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае — записываемый pointer на record ресурса.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_rr_get(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Получите недоступную для record record ресурса на основе раздела и index.

**Результат:** NULL при неправильном использовании, в противном случае константный pointer на record ресурса.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(dnsrec := input_dnsrec; sect := input_sect; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `ares_dns_record_t *` | [in] Инициализированный object record |
| `id` | `unsigned short` | [in] DNS Идентификатор запроса |

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

Перезаписать идентификатор запроса DNS.

**Результат:** ARES_TRUE в случае успеха, ARES_FALSE в случае ошибки использования.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_record_set_id(dnsrec := input_dnsrec; id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const unsigned char *` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Добавьте данные значения двоичного array (ABINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение будет добавлено как последний элемент array.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_add_abin(dns_rr := input_dns_rr; key := input_key; val := input_val; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index для удаления |

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx )
```

Удалить данные значения двоичного array (ABINP) для указанной record ресурса и ключа по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение в index будет удалено.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_del_abin(dns_rr := input_dns_rr; key := input_key; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `unsigned short` | [in] Идентификатор ключа record опции. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_opt_byid ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt )
```

Удалите опцию для RR по идентификатору.

**Результат:** ARES_SUCCESS, если удален, ARES_ENOTFOUND, если не найден.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(dns_rr := input_dns_rr; key := input_key; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index значения для получения |
| `len` | `size_t *` | [out] Длина возвращаемых двоичных данных |

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

Получите pointer на данные двоичного array по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Если ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину. Если вы хотите объединить все элементы array, вместо этого можно использовать ares_dns_rr_get_bin().

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_abin(dns_rr := input_dns_rr; key := input_key; idx := input_idx; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите счетчик array сохраненных двоичных значений. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP.

**Результат:** количество значений

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv4. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** pointer на адрес ipv4 или NULL в случае ошибки

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_addr(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите pointer на адрес ipv6. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** pointer на адрес ipv6 или NULL в случае ошибки

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `len` | `size_t *` | [out] Длина возвращаемых двоичных данных |

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

Получите pointer на двоичные данные. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP,  или ARES_DATATYPE_ABINP. Если BINP или ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину.

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_bin(dns_rr := input_dns_rr; key := input_key; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

Получить class record ресурса

**Результат:** class

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_class(rr := input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `cnt` | `size_t *` | [out] Количество возвращенных ключей |

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

Получите список ключей record ресурсов, которые можно установить или получить для type record ресурса.

**Результат:** array ключей, связанных с record ресурса

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_keys(type := input_type; cnt := input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

Получить имя/имя хоста record ресурса

**Результат:** Имя

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_name(rr := input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index record опциона |
| `val` | `const unsigned char * *` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений.  Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `size_t *` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

Получите опцию RR по index.

**Результат:** Ключ/идентификатор опции в случае успеха, 65535 в случае неправильного использования.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_opt(dns_rr := input_dns_rr; key := input_key; idx := input_idx; val := input_val; val_len := input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `unsigned short` | [in] Идентификатор ключа record опции (это не index). |
| `val` | `const unsigned char * *` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений. Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `size_t *` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

Получите опцию для RR по ключу/идентификатору опции.

**Результат:** ARES_TRUE при успехе, ARES_FALSE при неправильном использовании.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(dns_rr := input_dns_rr; key := input_key; opt := input_opt; val := input_val; val_len := input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите количество опций, сохраненных для RR.

**Результат:** count или 0, если нет.

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить pointer на string. Может использоваться только с ключами с datatype ARES_DATATYPE_STR и ARES_DATATYPE_NAME.

**Результат:** string pointer или NULL в случае ошибки

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_str(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

Получите record ресурса TTL.

**Результат:** TTL

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(rr := input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

Получить type record ресурса

**Результат:** type

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_type(rr := input_rr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получите 16-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** 16-битное integer без знака

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_u16(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 32-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** 32-битное integer без знака

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_u32(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `const ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Получить 8-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** 8-битное integer без знака

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_get_u8(dns_rr := input_dns_rr; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

Получите datatype, связанный с ключом record ресурса.

**Результат:** datatype

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

Получите type record ресурса DNS, связанный с ключом record ресурса.

**Результат:** DNS type record ресурса

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] DNS Ресурсный parameter record |

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

Строковое представление parameter record ресурса DNS

**Результат:** string

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `const struct in_addr *` | [in] pointer на адрес ipv4, который нужно использовать. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

Установите datatype адреса ipv4 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_addr(dns_rr := input_dns_rr; key := input_key; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `const struct ares_in6_addr *` | [in] pointer на IPv6-адрес, который нужно использовать. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

Установите datatype адреса ipv6 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(dns_rr := input_dns_rr; key := input_key; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const unsigned char *` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Установите двоичные данные (BIN или BINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN или ARES_DATATYPE_BINP.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_bin(dns_rr := input_dns_rr; key := input_key; val := input_val; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `unsigned short` | [in] Идентификатор ключа record опции. |
| `val` | `const unsigned char *` | [out] Опционально. Значение, которое можно связать с опцией. |
| `val_len` | `size_t` | [out] Длина переданного значения. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

Установите опцию для RR.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_opt(dns_rr := input_dns_rr; key := input_key; opt := input_opt; val := input_val; val_len := input_val_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const char *` | [in] pointer на string, которую необходимо установить. |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

Установите строковые данные для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_STR или ARES_DATATYPE_NAME.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_str(dns_rr := input_dns_rr; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `unsigned short` | [in] 16-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u16 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short val )
```

Установите 16-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_u16(dns_rr := input_dns_rr; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `unsigned int` | [in] 32-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u32 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned int val )
```

Установите 32-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_u32(dns_rr := input_dns_rr; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dns_rr` | `ares_dns_rr_t *` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `unsigned char` | [in] 8-битное integer без знака |

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u8 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned char val )
```

Установите 8-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_rr_set_u8(dns_rr := input_dns_rr; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `section` | `ares_dns_section_t` | Раздел [in] |

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

Строковое представление раздела record ресурса DNS

**Результат:** string

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_section_tostr(section := input_section)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dnsrec` | `const ares_dns_record_t *` | [in] pointer на инициализированный и заполненный object record DNS. |
| `buf` | `unsigned char * *` | [out] pointer, передаваемый по ссылке, который необходимо заполнить сообщением DNS.  Вызывающий объект должен вызвать ares_free_string(). |
| `buf_len` | `size_t *` | [out] Длина возвращенного buffer, содержащего сообщение DNS. |

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

Напишите полное сообщение DNS.

**Результат:** ARES_SUCCESS об успехе

**Форма вызова:**

```lm2
net\dns\cares\ares_dns_write(dnsrec := input_dnsrec; buf := input_buf; buf_len := input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `ares_channel_t * *` | Параметр исходного C-объявления. |
| `src` | `const ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

ares_dup() дублирует handle канала со всеми его параметрами и возвращает новый handle канала.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_dup(dest := input_dest; src := input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoded` | `const unsigned char *` | Параметр исходного C-объявления. |
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `s` | `char * *` | Параметр исходного C-объявления. |
| `enclen` | `long *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_expand_name(encoded := input_encoded; abuf := input_abuf; alen := input_alen; s := input_s; enclen := input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `encoded` | `const unsigned char *` | Параметр исходного C-объявления. |
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `s` | `unsigned char * *` | Параметр исходного C-объявления. |
| `enclen` | `long *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_expand_string(encoded := input_encoded; abuf := input_abuf; alen := input_alen; s := input_s; enclen := input_enclen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `read_fds` | `fd_set *` | Параметр исходного C-объявления. |
| `write_fds` | `fd_set *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dataptr` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

* ares_free_data() — внешняя function API. * * Эта function должна использоваться приложением для освобождения memory данных, * которая была выделена внутри некоторой function c-ares и для которой pointer * уже был возвращен вызывающему приложению. Список * function c-ares, возвращающих pointer, которые необходимо освободить с помощью этой * function: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_free_data(dataptr := input_dataptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)


<a id="method-capi_68fdf2dc52c98222"></a>
## `ares_free_hostent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `host` | `struct hostent *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_free_hostent ( struct hostent * host )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_free_hostent(host := input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c49114d93684ea26"></a>
## `ares_free_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_free_string ( void * str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_free_string(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f018e78b7c0d450"></a>
## `ares_freeaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ai` | `struct ares_addrinfo *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_freeaddrinfo ( struct ares_addrinfo * ai )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_freeaddrinfo(ai := input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `struct ares_addr_node * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
net\dns\cares\ares_get_servers_csv(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `struct ares_addr_port_node * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `node` | `const char *` | Параметр исходного C-объявления. |
| `service` | `const char *` | Параметр исходного C-объявления. |
| `hints` | `const struct ares_addrinfo_hints *` | Параметр исходного C-объявления. |
| `callback` | `ares_addrinfo_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_getaddrinfo(channel := input_channel; node := input_node; service := input_service; hints := input_hints; callback := input_callback; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `addr` | `const void *` | Параметр исходного C-объявления. |
| `addrlen` | `int` | Параметр исходного C-объявления. |
| `family` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_host_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_gethostbyaddr(channel := input_channel; addr := input_addr; addrlen := input_addrlen; family := input_family; callback := input_callback; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `family` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_host_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `family` | `int` | Параметр исходного C-объявления. |
| `host` | `struct hostent * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_gethostbyname_file(channel := input_channel; name := input_name; family := input_family; host := input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `sa` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `salen` | `ares_socklen_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_nameinfo_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_getnameinfo(channel := input_channel; sa := input_sa; salen := input_salen; flags := input_flags; callback := input_callback; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `socks` | `ares_socket_t *` | Параметр исходного C-объявления. |
| `numsocks` | `int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `af` | `int` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `dst` | `char *` | Параметр исходного C-объявления. |
| `size` | `ares_socklen_t` | Параметр исходного C-объявления. |

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

char * inet_ntop(af, src, dst, size) преобразует адрес сетевого format в format представления.

**Результат:** pointer на адрес format представления («dst») или NULL (см. номер ошибки).
автор:
Пол Викси, 1996.

**Форма вызова:**

```lm2
net\dns\cares\ares_inet_ntop(af := input_af; src := input_src; dst := input_dst; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `af` | `int` | Параметр исходного C-объявления. |
| `src` | `const char *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

int inet_pton(af, src, dst) преобразует адрес (не сеть) из представления в сетевой format, например POSIX inet_pton(). Длина префикса "/bits" обозначает префикс, а не адрес (RFC 4291 раздел 2.3 по сравнению с текстовыми формами адреса из раздела 2.2), и отклоняется; В случае успеха dst всегда записывается полностью (4 byte для AF_INET, 16 byte для AF_INET6). Для сети с длиной префикса используйте ares_inet_net_pton().

**Результат:** 1 в случае успеха, 0, если src не является допустимым адресом для af (как это делает POSIX
inet_pton()  для любого неразбираемого ввода), или -1 с errno, установленным в EAFNOSUPPORT, если af не поддерживается.

**Форма вызова:**

```lm2
net\dns\cares\ares_inet_pton(af := input_af; src := input_src; dst := input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channelptr` | `ares_channel_t * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

Из бионических источников

**Native result:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channelptr` | `ares_channel_t * *` | Параметр исходного C-объявления. |
| `options` | `const struct ares_options *` | Параметр исходного C-объявления. |
| `optmask` | `int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_init_options(channelptr := input_channelptr; options := input_options; optmask := input_optmask)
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

**Форма вызова:**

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

**Форма вызова:**

```lm2
net\dns\cares\ares_library_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a55036aae11e3df"></a>
## `ares_library_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_library_init ( int flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_library_init(flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6baf33201308c6cb"></a>
## `ares_library_init_android`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `connectivity_manager` | `jobject` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_library_init_android ( jobject connectivity_manager )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_library_init_android(connectivity_manager := input_connectivity_manager)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_698a5eec775b2fb5"></a>
## `ares_library_init_jvm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jvm` | `JavaVM *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_library_init_jvm ( JavaVM * jvm )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_library_init_jvm(jvm := input_jvm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc92568cc42f1100"></a>
## `ares_library_init_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `int` | Параметр исходного C-объявления. |
| `amalloc` | `void * ( * ) ( size_t size )` | Параметр исходного C-объявления. |
| `afree` | `void ( * ) ( void * ptr )` | Параметр исходного C-объявления. |
| `arealloc` | `void * ( * ) ( void * ptr , size_t size )` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_library_init_mem ( int flags , void * ( * amalloc ) ( size_t size ) , void ( * afree ) ( void * ptr ) , void * ( * arealloc ) ( void * ptr , size_t size ) )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_library_init_mem(flags := input_flags; amalloc := input_amalloc; afree := input_afree; arealloc := input_arealloc)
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

**Форма вызова:**

```lm2
net\dns\cares\ares_library_initialized()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `dnsclass` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `id` | `unsigned short` | Параметр исходного C-объявления. |
| `rd` | `int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char * *` | Параметр исходного C-объявления. |
| `buflen` | `int *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_mkquery ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `host` | `struct hostent * *` | Параметр исходного C-объявления. |
| `addrttls` | `struct ares_addrttl *` | Параметр исходного C-объявления. |
| `naddrttls` | `int *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

* Анализируем buffer, начиная с *abuf и длиной alen byte, * ранее полученный в результате вызова ares_search. Поместите результаты в *host, если оно не равно нулю. * Кроме того, если значение addrttls не равно null, поместите в этот array до *naddrttls IPv4-address вместе с * их TTL и задайте для *naddrttls количество address, * записанных таким образом.

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `host` | `struct hostent * *` | Параметр исходного C-объявления. |
| `addrttls` | `struct ares_addr6ttl *` | Параметр исходного C-объявления. |
| `naddrttls` | `int *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_aaaa_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addr6ttl * addrttls , int * naddrttls )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `caa_out` | `struct ares_caa_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `mx_out` | `struct ares_mx_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `naptr_out` | `struct ares_naptr_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `host` | `struct hostent * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `addr` | `const void *` | Параметр исходного C-объявления. |
| `addrlen` | `int` | Параметр исходного C-объявления. |
| `family` | `int` | Параметр исходного C-объявления. |
| `host` | `struct hostent * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `soa_out` | `struct ares_soa_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `srv_out` | `struct ares_srv_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `txt_out` | `struct ares_txt_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `txt_out` | `struct ares_txt_ext * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `abuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `alen` | `int` | Параметр исходного C-объявления. |
| `uri_out` | `struct ares_uri_reply * *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `read_fds` | `fd_set *` | Параметр исходного C-объявления. |
| `write_fds` | `fd_set *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

На проводе произошло что-то интересное, или произошел timeout. Посмотрите, что происходит, и отреагируйте соответствующим образом.

**Native result:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)


<a id="method-capi_3a37d80311d6830f"></a>
## `ares_process_fd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `read_fd` | `ares_socket_t` | Параметр исходного C-объявления. |
| `write_fd` | `ares_socket_t` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_process_fd ( ares_channel_t * channel , ares_socket_t read_fd , ares_socket_t write_fd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_process_fd(channel := input_channel; read_fd := input_read_fd; write_fd := input_write_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] Инициализированный канал Ares |
| `events` | `const ares_fd_events_t *` | [in] array file descriptor с событиями.  Может быть NULL, если нет событий, но может быть timeout для обработки. |
| `nevents` | `size_t` | [in] Количество элементов в array событий.  Может быть 0, если нет событий, но может быть timeout для обработки. |
| `flags` | `unsigned int` | [in] flag для изменения поведения команды процесса. |

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

Обработка событий для нескольких file descriptor на основе mask событий, связанной с каждым file descriptor. Рекомендуется вызывать ares_process_fd() несколько раз, поскольку это приведет к срабатыванию дополнительной логики, такой как обработка timeout при каждом вызове.

**Результат:** ARES_ENOMEM при нехватке memory, ARES_EFORMERR при неправильном использовании, в противном случае ARES_SUCCESS

**Форма вызова:**

```lm2
net\dns\cares\ares_process_fds(channel := input_channel; events := input_events; nevents := input_nevents; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)


<a id="method-capi_43e22a64386cf964"></a>
## `ares_process_pending_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_process_pending_write ( ares_channel_t * channel )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_process_pending_write(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `dnsclass` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void ares_query ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] pointer на канал, по которому будут отправляться запросы. |
| `name` | `const char *` | [in] Имя запроса |
| `dnsclass` | `ares_dns_class_t` | [in] DNS class |
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `void *` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `unsigned short *` | [out] Запрос ID |

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Выполните запрос DNS с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова:**

```lm2
net\dns\cares\ares_query_dnsrec(channel := input_channel; name := input_name; dnsclass := input_dnsclass; type := input_type; callback := input_callback; arg := input_arg; qid := input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | [in] Инициализированный канал Ares |

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

Получите общее количество активных запросов, ожидающих ответов от серверов. Некоторые запросы c-ares могут порождать несколько запросов, например ares_getaddrinfo() при использовании AF_UNSPEC, что будет отражено в этом числе.

**Результат:** Количество активных запросов к серверам

**Форма вызова:**

```lm2
net\dns\cares\ares_queue_active_queries(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] Инициализированный канал Ares |
| `timeout_ms` | `int` | [in] Количество миллисекунд ожидания опустошения queue. -1 для бесконечности. |

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

Блокировать до тех пор, пока не будет получено уведомление о том, что в queue больше нет запросов или пока не истечет указанное timeout.

Должно быть, уже не удерживается lock канала, только публичная function.

**Результат:** ARES_ENOTIMP, если не реализована поддержка потоков, ARES_ETIMEOUT, если истекает запрошенный timeout, ARES_SUCCESS, когда queue пуста.

**Форма вызова:**

```lm2
net\dns\cares\ares_queue_wait_empty(channel := input_channel; timeout_ms := input_timeout_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211) · [ares.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1220)


<a id="method-capi_741974da32c24070"></a>
## `ares_reinit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN ares_status_t ares_reinit ( ares_channel_t * channel )
```

**Native result:** `ares_status_t`.

**Форма вызова:**

```lm2
net\dns\cares\ares_reinit(channel := input_channel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `options` | `struct ares_options *` | Параметр исходного C-объявления. |
| `optmask` | `int *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_save_options(channel := input_channel; options := input_options; optmask := input_optmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `dnsclass` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

Найдите имя DNS по заданному class и type. Обертка вокруг ares_search_int(), в которой сначала создается record DNS для поиска.

**Native result:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `const ares_dns_record_t *` | [in] pointer на инициализированный и заполненный object record DNS. |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `void *` | [in] Дополнительный argument, передаваемый в callback. |

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

Найдите полное сообщение DNS.

Найдите record DNS. Обертка ares_search_int().

**Результат:** Один из status code c-ares.  Во всех случаях, за исключением ARES_EFORMERR из-за неправильного использования, этот error code также будет отправлен в предоставленный callback.

**Форма вызова:**

```lm2
net\dns\cares\ares_search_dnsrec(channel := input_channel; dnsrec := input_dnsrec; callback := input_callback; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871) · [ares.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L882)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `qbuf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `qlen` | `int` | Параметр исходного C-объявления. |
| `callback` | `ares_callback` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `const ares_dns_record_t *` | [in] DNS record для отправки |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `void *` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `unsigned short *` | [out] Запрос ID |

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Отправьте запрос DNS как ares_dns_record_t с callback, содержащим проанализированную record DNS.

**Результат:** Один из status code c-ares.

**Форма вызова:**

```lm2
net\dns\cares\ares_send_dnsrec(channel := input_channel; dnsrec := input_dnsrec; callback := input_callback; arg := input_arg; qid := input_qid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `local_dev_name` | `const char *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

local_dev_name должен заканчиваться нулем.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_local_dev(channel := input_channel; local_dev_name := input_local_dev_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526) · [ares.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L527)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `local_ip` | `unsigned int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

Следующие 3 настраивают локальную binding для исходящего соединения socket. Используйте их для указания источника IP и/или сетевого устройства в многосетевых системах.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_local_ip4(channel := input_channel; local_ip := input_local_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `local_ip6` | `const unsigned char *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

local_ip6 должен иметь длину 16 byte.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_local_ip6(channel := input_channel; local_ip6 := input_local_ip6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522) · [ares.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L523)


<a id="method-capi_95ed920f8fd47384"></a>
## `ares_set_pending_write_cb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `callback` | `ares_pending_write_cb` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_pending_write_cb ( ares_channel_t * channel , ares_pending_write_cb callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_pending_write_cb(channel := input_channel; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b75362b8fd7ff0dd"></a>
## `ares_set_server_state_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `callback` | `ares_server_state_callback` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_server_state_callback ( ares_channel_t * channel , ares_server_state_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_server_state_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `const struct ares_addr_node *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `const char *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

format входящей string: хост[:порт][,хост[:порт]]...

Мы все равно продолжим и будем чтить порты

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_servers_csv(channel := input_channel; servers := input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184) · [ares.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1185)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `const struct ares_addr_port_node *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `servers` | `const char *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_servers_ports_csv(channel := input_channel; servers := input_servers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fdfc5ebc0e98255"></a>
## `ares_set_socket_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `callback` | `ares_sock_create_callback` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_socket_callback ( ares_channel_t * channel , ares_sock_create_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_socket_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8f5e9ed10e6718d"></a>
## `ares_set_socket_configure_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `callback` | `ares_sock_config_callback` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN void ares_set_socket_configure_callback ( ares_channel_t * channel , ares_sock_config_callback callback , void * user_data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_socket_configure_callback(channel := input_channel; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `funcs` | `const struct ares_socket_functions *` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | [in] Инициализированный канал c-ares. |
| `funcs` | `const struct ares_socket_functions_ex *` | [in] structure, регистрирующая реализации различных function.  См. определение structure. Это будет продублировано и не обязательно должно существовать после жизни этого вызова. |
| `user_data` | `void *` | [in] Пользовательские данные, которые будут передаваться при каждом вызове зарегистрированных callback. |

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

Переопределите собственные function socket для OS с помощью предоставленного набора. Можно указать дополнительный преобразователь пользовательских данных, который будет передаваться в каждый зарегистрированный callback. Заменяет ares_set_socket_functions().

**Результат:** ARES_SUCCESS в случае успеха или другой error code, например ARES_EFORMERR, в случае неправильного использования.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_socket_functions_ex(channel := input_channel; funcs := input_funcs; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `ares_channel_t *` | Параметр исходного C-объявления. |
| `sortstr` | `const char *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\dns\cares\ares_set_sortlist(channel := input_channel; sortstr := input_sortstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `int` | Параметр исходного C-объявления. |

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\dns\cares\ares_strerror(code := input_code)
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

**Форма вызова:**

```lm2
net\dns\cares\ares_threadsafety()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `channel` | `const ares_channel_t *` | Параметр исходного C-объявления. |
| `maxtv` | `struct timeval *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Native result:** `struct timeval *`.

**Форма вызова:**

```lm2
net\dns\cares\ares_timeout(channel := input_channel; maxtv := input_maxtv; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `version` | `int *` | Параметр исходного C-объявления. |

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\dns\cares\ares_version(version := input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
