# network_extra:mdns — справка по методам

Закреплённая версия исходников: `snapshot a569c4759bd4`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `answer` | `c.mdns_record_t` | — |
| `authority` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `authority_count` | `size_t` | — |
| `additional` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `additional_count` | `size_t` | — |

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

**Native result:** `int`.

**Форма вызова [`mdns_announce_multicast`](../net.lm2#L3880):**

```lm2
net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `data` | `@` | — |
| `record_type` | `c.mdns_record_type_t` | — |
| `name` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `name_length` | `size_t` | — |
| `string_table` | `@c.mdns_string_table_t` | — |

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Форма вызова [`mdns_answer_add_question_unicast`](../net.lm2#L4055):**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efea4498a780a29f"></a>
## `mdns_answer_add_record`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `data` | `@` | — |
| `record` | `c.mdns_record_t` | — |
| `string_table` | `@c.mdns_string_table_t` | — |

```c
static inline void * mdns_answer_add_record ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Форма вызова [`mdns_answer_add_record`](../net.lm2#L4024):**

```lm2
net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b05b0d71f487e44f"></a>
## `mdns_answer_add_record_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `data` | `@` | — |
| `record` | `c.mdns_record_t` | — |
| `string_table` | `@c.mdns_string_table_t` | — |

```c
static inline void * mdns_answer_add_record_header ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Форма вызова [`mdns_answer_add_record_header`](../net.lm2#L4033):**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `data` | `@` | — |
| `records` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `record_count` | `size_t` | — |
| `rclass` | `c.uint16_t` | — |
| `ttl` | `c.uint32_t` | — |
| `string_table` | `@c.mdns_string_table_t` | — |

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Форма вызова [`mdns_answer_add_txt_record`](../net.lm2#L4006):**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `records` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `record_count` | `size_t` | — |

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Native result:** `uint16_t`.

**Форма вызова [`mdns_answer_get_record_count`](../net.lm2#L3441):**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `answer` | `c.mdns_record_t` | — |
| `authority` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `authority_count` | `size_t` | — |
| `additional` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `additional_count` | `size_t` | — |
| `rclass` | `c.uint16_t` | — |
| `ttl` | `c.uint32_t` | — |

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Native result:** `int`.

**Форма вызова [`mdns_answer_multicast_rclass_ttl`](../net.lm2#L3938):**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `callback` | `c.mdns_record_callback_fn` | — |
| `user_data` | `@` | — |

```c
static inline size_t mdns_discovery_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

**Native result:** `size_t`.

**Форма вызова [`mdns_discovery_recv`](../net.lm2#L3817):**

```lm2
net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |

```c
static inline int mdns_discovery_send ( int sock )
```

Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Native result:** `int`.

**Форма вызова [`mdns_discovery_send`](../net.lm2#L3404):**

```lm2
net\discovery\mdns\mdns_discovery_send(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rawdata` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Native result:** `mdns_string_pair_t`.

**Форма вызова [`mdns_get_next_substring`](../net.lm2#L3612):**

```lm2
net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `answer` | `c.mdns_record_t` | — |
| `authority` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `authority_count` | `size_t` | — |
| `additional` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `additional_count` | `size_t` | — |

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

**Native result:** `int`.

**Форма вызова [`mdns_goodbye_multicast`](../net.lm2#L3894):**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)


<a id="method-capi_bc9e0d8a3104f2cc"></a>
## `mdns_htonl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | — |
| `val` | `c.uint32_t` | — |

```c
static inline void * mdns_htonl ( void * data , uint32_t val )
```

**Native result:** `void *`.

**Форма вызова [`mdns_htonl`](../net.lm2#L3962):**

```lm2
net\discovery\mdns\mdns_htonl(input_data input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d424090b5ccc1ee0"></a>
## `mdns_htons`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | — |
| `val` | `c.uint16_t` | — |

```c
static inline void * mdns_htons ( void * data , uint16_t val )
```

**Native result:** `void *`.

**Форма вызова [`mdns_htons`](../net.lm2#L3950):**

```lm2
net\discovery\mdns\mdns_htons(input_data input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86bb8d8fb1a9f919"></a>
## `mdns_is_string_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `c.uint8_t` | — |

```c
static inline int mdns_is_string_ref ( uint8_t val )
```

**Native result:** `int`.

**Форма вызова [`mdns_is_string_ref`](../net.lm2#L3392):**

```lm2
net\discovery\mdns\mdns_is_string_ref(input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Native result:** `int`.

**Форма вызова [`mdns_multicast_send`](../net.lm2#L3712):**

```lm2
net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `query` | `c.lmx_network_extra_mdns_readonly_mdns_query_t_6d54b1cd4e` | — |
| `count` | `size_t` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `query_id` | `c.uint16_t` | — |

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

**Native result:** `int`.

**Форма вызова [`mdns_multiquery_send`](../net.lm2#L3636):**

```lm2
net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Native result:** `uint32_t`.

**Форма вызова [`mdns_ntohl`](../net.lm2#L3382):**

```lm2
net\discovery\mdns\mdns_ntohl(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

Реализации

**Native result:** `uint16_t`.

**Форма вызова [`mdns_ntohs`](../net.lm2#L3373):**

```lm2
net\discovery\mdns\mdns_ntohs(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `answer` | `c.mdns_record_t` | — |
| `authority` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `authority_count` | `size_t` | — |
| `additional` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `additional_count` | `size_t` | — |

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Native result:** `int`.

**Форма вызова [`mdns_query_answer_multicast`](../net.lm2#L3910):**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `address` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `address_size` | `size_t` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `query_id` | `c.uint16_t` | — |
| `record_type` | `c.mdns_record_type_t` | — |
| `name` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `name_length` | `size_t` | — |
| `answer` | `c.mdns_record_t` | — |
| `authority` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `authority_count` | `size_t` | — |
| `additional` | `c.lmx_network_extra_mdns_readonly_mdns_record_t_97a0fd35a0` | — |
| `additional_count` | `size_t` | — |

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Native result:** `int`.

**Форма вызова [`mdns_query_answer_unicast`](../net.lm2#L3770):**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `callback` | `c.mdns_record_callback_fn` | — |
| `user_data` | `@` | — |
| `query_id` | `int` | — |

```c
static inline size_t mdns_query_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data , int query_id )
```

Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

**Native result:** `size_t`.

**Форма вызова [`mdns_query_recv`](../net.lm2#L3853):**

```lm2
net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `type` | `c.mdns_record_type_t` | — |
| `name` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `length` | `size_t` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `query_id` | `c.uint16_t` | — |

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

**Native result:** `int`.

**Форма вызова [`mdns_query_send`](../net.lm2#L3796):**

```lm2
net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |
| `addr` | `c.lmx_network_extra_mdns_struct_sockaddr_in_a447732bfa` | — |

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

Анализ record A, возвращает адрес IPv4 в record.

**Native result:** `struct sockaddr_in *`.

**Форма вызова [`mdns_record_parse_a`](../net.lm2#L3538):**

```lm2
net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |
| `addr` | `c.lmx_network_extra_mdns_struct_sockaddr_in6_f4205ffbdf` | — |

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

Анализ record AAAA, возвращает IPv6-адрес в record.

**Native result:** `struct sockaddr_in6 *`.

**Форма вызова [`mdns_record_parse_aaaa`](../net.lm2#L3598):**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |
| `strbuffer` | `@char` | — |
| `capacity` | `size_t` | — |

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

function анализа record

Разобрать record PTR, возвращает имя в record.

**Native result:** `mdns_string_t`.

**Форма вызова [`mdns_record_parse_ptr`](../net.lm2#L3579):**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |
| `strbuffer` | `@char` | — |
| `capacity` | `size_t` | — |

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

**Native result:** `mdns_record_srv_t`.

**Форма вызова [`mdns_record_parse_srv`](../net.lm2#L3559):**

```lm2
net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `size_t` | — |
| `length` | `size_t` | — |
| `records` | `@c.mdns_record_txt_t` | — |
| `capacity` | `size_t` | — |

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

**Native result:** `size_t`.

**Форма вызова [`mdns_record_parse_txt`](../net.lm2#L3519):**

```lm2
net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)


<a id="method-capi_bc34ebced1b41a21"></a>
## `mdns_record_update_rclass_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `record` | `@c.mdns_record_t` | — |
| `rclass` | `c.uint16_t` | — |
| `ttl` | `c.uint32_t` | — |

```c
static inline void mdns_record_update_rclass_ttl ( mdns_record_t * record , uint16_t rclass , uint32_t ttl )
```

**Native result:** `void`.

**Форма вызова [`mdns_record_update_rclass_ttl`](../net.lm2#L4082):**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `from` | `c.lmx_network_extra_mdns_readonly_struct_sockaddr_84afd3d128` | — |
| `addrlen` | `size_t` | — |
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `@size_t` | — |
| `type` | `c.mdns_entry_type_t` | — |
| `query_id` | `c.uint16_t` | — |
| `records` | `size_t` | — |
| `callback` | `c.mdns_record_callback_fn` | — |
| `user_data` | `@` | — |

```c
static inline size_t mdns_records_parse ( int sock , const struct sockaddr * from , size_t addrlen , const void * buffer , size_t size , size_t * offset , mdns_entry_type_t type , uint16_t query_id , size_t records , mdns_record_callback_fn callback , void * user_data )
```

**Native result:** `size_t`.

**Форма вызова [`mdns_records_parse`](../net.lm2#L3666):**

```lm2
net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |

```c
static inline void mdns_socket_close ( int sock )
```

Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

**Native result:** `void`.

**Форма вызова [`mdns_socket_close`](../net.lm2#L3413):**

```lm2
net\discovery\mdns\mdns_socket_close(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `callback` | `c.mdns_record_callback_fn` | — |
| `user_data` | `@` | — |

```c
static inline size_t mdns_socket_listen ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

**Native result:** `size_t`.

**Форма вызова [`mdns_socket_listen`](../net.lm2#L3829):**

```lm2
net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `c.lmx_network_extra_mdns_readonly_struct_sockaddr_in_2ab5f27260` | — |

```c
static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )
```

mDNS/DNS-SD публичный API

Откройте и настройте socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Native result:** `int`.

**Форма вызова [`mdns_socket_open_ipv4`](../net.lm2#L3362):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `c.lmx_network_extra_mdns_readonly_struct_sockaddr_in6_6d523c0b52` | — |

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Native result:** `int`.

**Форма вызова [`mdns_socket_open_ipv6`](../net.lm2#L3351):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `saddr` | `c.lmx_network_extra_mdns_readonly_struct_sockaddr_in_2ab5f27260` | — |

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Native result:** `int`.

**Форма вызова [`mdns_socket_setup_ipv4`](../net.lm2#L3698):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `saddr` | `c.lmx_network_extra_mdns_readonly_struct_sockaddr_in6_6d523c0b52` | — |

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Native result:** `int`.

**Форма вызова [`mdns_socket_setup_ipv6`](../net.lm2#L3682):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer_lhs` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size_lhs` | `size_t` | — |
| `ofs_lhs` | `@size_t` | — |
| `buffer_rhs` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size_rhs` | `size_t` | — |
| `ofs_rhs` | `@size_t` | — |

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

**Native result:** `int`.

**Форма вызова [`mdns_string_equal`](../net.lm2#L3464):**

```lm2
net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `@size_t` | — |
| `str` | `@char` | — |
| `capacity` | `size_t` | — |

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

Внутренние function

**Native result:** `mdns_string_t`.

**Форма вызова [`mdns_string_extract`](../net.lm2#L3483):**

```lm2
net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `length` | `size_t` | — |
| `c` | `char` | — |
| `offset` | `size_t` | — |

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Native result:** `size_t`.

**Форма вызова [`mdns_string_find`](../net.lm2#L3429):**

```lm2
net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | — |
| `capacity` | `size_t` | — |
| `data` | `@` | — |
| `name` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `length` | `size_t` | — |
| `string_table` | `@c.mdns_string_table_t` | — |

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Форма вызова [`mdns_string_make`](../net.lm2#L3982):**

```lm2
net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bed42eb848210876"></a>
## `mdns_string_make_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | — |
| `capacity` | `size_t` | — |
| `ref_offset` | `size_t` | — |

```c
static inline void * mdns_string_make_ref ( void * data , size_t capacity , size_t ref_offset )
```

**Native result:** `void *`.

**Форма вызова [`mdns_string_make_ref`](../net.lm2#L4069):**

```lm2
net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |
| `offset` | `@size_t` | — |

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Native result:** `int`.

**Форма вызова [`mdns_string_skip`](../net.lm2#L3497):**

```lm2
net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_402df844843cc741"></a>
## `mdns_string_table_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string_table` | `@c.mdns_string_table_t` | — |
| `offset` | `size_t` | — |

```c
static inline void mdns_string_table_add ( mdns_string_table_t * string_table , size_t offset )
```

**Native result:** `void`.

**Форма вызова [`mdns_string_table_add`](../net.lm2#L4113):**

```lm2
net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string_table` | `@c.mdns_string_table_t` | — |
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `capacity` | `size_t` | — |
| `str` | `c.lmx_network_extra_mdns_readonly_char_0e9ded03be` | — |
| `first_length` | `size_t` | — |
| `total_length` | `size_t` | — |

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Native result:** `size_t`.

**Форма вызова [`mdns_string_table_find`](../net.lm2#L4102):**

```lm2
net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | — |
| `address` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `address_size` | `size_t` | — |
| `buffer` | `c.lmx_network_extra_mdns_readonly_void_1a744a92d1` | — |
| `size` | `size_t` | — |

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Native result:** `int`.

**Форма вызова [`mdns_unicast_send`](../net.lm2#L3730):**

```lm2
net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
