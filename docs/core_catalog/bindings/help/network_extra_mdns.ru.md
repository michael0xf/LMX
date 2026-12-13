# network_extra:mdns — справка по методам

Закреплённая версия исходников: `snapshot a569c4759bd4`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `mdns_ntohs`

В сообщении DNS старший байт числа идёт первым. Прочитаем два байта `12 34` в шестнадцатеричной записи.

```lm2
DnsNumber:
    const: @: bytes
    return: uint16_t
    run:
        return: net\discovery\mdns\mdns_ntohs(bytes)
```

Получаем число `0x1234`, или 4660. Это значение уже можно использовать в вычислениях.

[`mdns_ntohs`](#method-capi_37a84d2fbf02d1ca)

## Практические примеры

- [Упаковать доменное имя в формат mDNS](#scenario-more_systems_mdns_name)

## Примеры вызовов

[`mdns_answer_get_record_count`](#worked-capi_bc5da6d05ca907af) · [`mdns_discovery_send`](#worked-capi_1a17c528ee5ca7a0) · [`mdns_is_string_ref`](#worked-capi_86bb8d8fb1a9f919) · [`mdns_record_parse_a`](#worked-capi_a74f2a5478d19ca2)

[`mdns_socket_close`](#worked-capi_3fddaf01b5767298) · [`mdns_socket_setup_ipv4`](#worked-capi_f95f9e332768de1b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `const: @mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `const: @mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_announce_multicast`](../net.lm2#L5065):**

```lm2
net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Реализация в заголовке:** [mdns.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1485) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

Источник: [mdns.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-287) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:291 (mdns: mdns_announce_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-291) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `record_type` | `mdns_record_type_t` | Тип ресурсной записи DNS в вопросе или ответе. † |
| `name` | `const: @char` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `name_length` | `size_t` | Длина или размер данных, на которые ссылается `name`. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_question_unicast`](../net.lm2#L5267):**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
```

**Реализация в заголовке:** [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)

Источник: [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1195 (mdns: mdns_answer_add_question_unicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195) · [Адаптер LMX: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5248)


<a id="method-capi_efea4498a780a29f"></a>
## `mdns_answer_add_record`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `record` | `mdns_record_t` | Ресурсная запись DNS с именем, типом, классом, временем жизни и полезными данными соответствующего типа. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_record ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_record`](../net.lm2#L5232):**

```lm2
net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
```

**Реализация в заголовке:** [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

Источник: [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1229 (mdns: mdns_answer_add_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)


<a id="method-capi_b05b0d71f487e44f"></a>
## `mdns_answer_add_record_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `record` | `mdns_record_t` | Ресурсная запись DNS с именем, типом, классом, временем жизни и полезными данными соответствующего типа. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_record_header ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_record_header`](../net.lm2#L5243):**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
```

**Реализация в заголовке:** [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

Источник: [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1212 (mdns: mdns_answer_add_record_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212) · [Адаптер LMX: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5217)


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `records` | `const: @mdns_record_t` | Исходный массив описаний ресурсных записей DNS. † |
| `record_count` | `size_t` | Число описаний ресурсных записей в переданном массиве. † |
| `rclass` | `uint16_t` | Класс записи DNS и используемые пакетом флаговые биты класса mDNS. † |
| `ttl` | `uint32_t` | Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_txt_record`](../net.lm2#L5293):**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
```

**Реализация в заголовке:** [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)

Источник: [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1299 (mdns: mdns_answer_add_txt_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299) · [Адаптер LMX: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5272)


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `records` | `const: @mdns_record_t` | Исходный массив описаний ресурсных записей DNS. † |
| `record_count` | `size_t` | Число описаний ресурсных записей в переданном массиве. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mdns_answer_get_record_count`](../net.lm2#L5342):**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
```

<a id="worked-capi_bc5da6d05ca907af"></a>
**Пример на LMX · `mdns_answer_get_record_count`**

Сравним результат `mdns_answer_get_record_count` с порогом 16, включая саму границу.

```lm2
uint16_t: measured := net\discovery\mdns\mdns_answer_get_record_count(records record_count)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)

Источник: [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1349 (mdns: mdns_answer_get_record_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349) · [Адаптер LMX: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5335)


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `const: @mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `const: @mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |
| `rclass` | `uint16_t` | Класс записи DNS и используемые пакетом флаговые биты класса mDNS. † |
| `ttl` | `uint32_t` | Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_answer_multicast_rclass_ttl`](../net.lm2#L5037):**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
```

**Реализация в заголовке:** [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)

Источник: [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1427 (mdns: mdns_answer_multicast_rclass_ttl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427) · [Адаптер LMX: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5013)


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `callback` | `mdns_record_callback_fn` | Обработчик вопросов и ресурсных записей DNS, найденных в принятых пакетах. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_discovery_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_discovery_recv`](../net.lm2#L4968):**

```lm2
net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
```

**Реализация в заголовке:** [mdns.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-879) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

Источник: [mdns.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-228) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-232) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-228) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:232 (mdns: mdns_discovery_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-232) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_discovery_send ( int sock )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_discovery_send`](../net.lm2#L4522):**

```lm2
net\discovery\mdns\mdns_discovery_send(input_sock)
```

<a id="worked-capi_1a17c528ee5ca7a0"></a>
**Пример на LMX · `mdns_discovery_send`**

Сверим ответ `mdns_discovery_send` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := net\discovery\mdns\mdns_discovery_send(sock)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [mdns.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-874) · [Адаптер LMX: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)

Источник: [mdns.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-223) · [Адаптер LMX: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515) · [mdns.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515) · [mdns.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-223) · [Адаптер LMX: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:226 (mdns: mdns_discovery_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-226) · [Адаптер LMX: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4515)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rawdata` | `const: @` | Исходные байты DNS-пакета с закодированной последовательностью меток. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `mdns_string_pair_t`.

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Нативный результат:** `mdns_string_pair_t`.

**Форма вызова [`mdns_get_next_substring`](../net.lm2#L4742):**

```lm2
net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
```

**Реализация в заголовке:** [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)

Источник: [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:529 (mdns: mdns_get_next_substring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529) · [Адаптер LMX: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4733)


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `const: @mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `const: @mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_goodbye_multicast`](../net.lm2#L5080):**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Реализация в заголовке:** [mdns.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1494) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

Источник: [mdns.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:298 (mdns: mdns_goodbye_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-298) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)


<a id="method-capi_bc9e0d8a3104f2cc"></a>
## `mdns_htonl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Целевой адрес для целого числа в сетевом порядке байтов. † |
| `val` | `uint32_t` | Целое в порядке байтов узла для записи в сетевом порядке байтов. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_htonl ( void * data , uint32_t val )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_htonl`](../net.lm2#L5330):**

```lm2
net\discovery\mdns\mdns_htonl(input_data input_val)
```

**Реализация в заголовке:** [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)

Источник: [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:380 (mdns: mdns_htonl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380) · [Адаптер LMX: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5323)


<a id="method-capi_d424090b5ccc1ee0"></a>
## `mdns_htons`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Целевой адрес для целого числа в сетевом порядке байтов. † |
| `val` | `uint16_t` | Целое в порядке байтов узла для записи в сетевом порядке байтов. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_htons ( void * data , uint16_t val )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_htons`](../net.lm2#L5318):**

```lm2
net\discovery\mdns\mdns_htons(input_data input_val)
```

**Реализация в заголовке:** [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)

Источник: [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:373 (mdns: mdns_htons)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373) · [Адаптер LMX: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5311)


<a id="method-capi_86bb8d8fb1a9f919"></a>
## `mdns_is_string_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `uint8_t` | Начальный байт DNS-метки для проверки признака ссылки сжатого имени. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_is_string_ref ( uint8_t val )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_is_string_ref`](../net.lm2#L5463):**

```lm2
net\discovery\mdns\mdns_is_string_ref(input_val)
```

<a id="worked-capi_86bb8d8fb1a9f919"></a>
**Пример на LMX · `mdns_is_string_ref`**

Сохраним ответ `mdns_is_string_ref` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0, flag := net\discovery\mdns\mdns_is_string_ref(val)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)

Источник: [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:524 (mdns: mdns_is_string_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524) · [Адаптер LMX: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5458)


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_multicast_send`](../net.lm2#L4858):**

```lm2
net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
```

**Реализация в заголовке:** [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)

Источник: [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:819 (mdns: mdns_multicast_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4848)


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `query` | `const: @mdns_query_t` | Массив DNS-вопросов с типом записи и именем в каждом элементе. † |
| `count` | `size_t` | Число DNS-вопросов в массиве запросов. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_multiquery_send`](../net.lm2#L5122):**

```lm2
net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов.

Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353.

Возвращает использованный запрос ID или <0 в случае ошибки.

</details>

**Реализация в заголовке:** [mdns.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1074) · [Адаптер LMX: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)

Источник: [mdns.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-245) · [Адаптер LMX: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102) · [mdns.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-254) · [Адаптер LMX: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102) · [mdns.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-245) · [Адаптер LMX: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:254 (mdns: mdns_multiquery_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-254) · [Адаптер LMX: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5102)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Исходный адрес целого числа в сетевом порядке байтов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mdns_ntohl`](../net.lm2#L4510):**

```lm2
net\discovery\mdns\mdns_ntohl(input_data)
```

**Реализация в заголовке:** [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)

Источник: [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:366 (mdns: mdns_ntohl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366) · [Адаптер LMX: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4505)


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

Реализации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @` | Исходный адрес целого числа в сетевом порядке байтов. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mdns_ntohs`](../net.lm2#L4501):**

```lm2
net\discovery\mdns\mdns_ntohs(input_data)
```

**Реализация в заголовке:** [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)

Источник: [mdns.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495) · [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495) · [mdns.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-356) · [Адаптер LMX: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:359 (mdns: mdns_ntohs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359) · [Адаптер LMX: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4495)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `const: @mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `const: @mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_answer_multicast`](../net.lm2#L5097):**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Реализация в заголовке:** [mdns.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1476) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

Источник: [mdns.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042) · [mdns.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:283 (mdns: mdns_query_answer_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-283) · [Адаптер LMX: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5042)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `address` | `const: @` | Адрес сокета назначения для одноадресного DNS-пакета. † |
| `address_size` | `size_t` | Длина или размер данных, на которые ссылается `address`. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |
| `record_type` | `mdns_record_type_t` | Тип ресурсной записи DNS в вопросе или ответе. † |
| `name` | `const: @char` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `name_length` | `size_t` | Длина или размер данных, на которые ссылается `name`. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `const: @mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `const: @mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_answer_unicast`](../net.lm2#L4918):**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Реализация в заголовке:** [mdns.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1363) · [Адаптер LMX: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)

Источник: [mdns.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-266) · [Адаптер LMX: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882) · [mdns.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882) · [mdns.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-266) · [Адаптер LMX: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:272 (mdns: mdns_query_answer_unicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-272) · [Адаптер LMX: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4882)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `callback` | `mdns_record_callback_fn` | Обработчик вопросов и ресурсных записей DNS, найденных в принятых пакетах. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `query_id` | `int` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_query_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data , int query_id )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_query_recv`](../net.lm2#L5008):**

```lm2
net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
```

**Реализация в заголовке:** [mdns.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1128) · [Адаптер LMX: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)

Источник: [mdns.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-257) · [Адаптер LMX: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987) · [mdns.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987) · [mdns.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-257) · [Адаптер LMX: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:263 (mdns: mdns_query_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-263) · [Адаптер LMX: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4987)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `type` | `mdns_record_type_t` | Запрашиваемый тип ресурсной записи DNS. † |
| `name` | `const: @char` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_send`](../net.lm2#L4945):**

```lm2
net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
```

**Реализация в заголовке:** [mdns.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1064) · [Адаптер LMX: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)

Источник: [mdns.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-235) · [Адаптер LMX: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923) · [mdns.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-242) · [Адаптер LMX: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923) · [mdns.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-235) · [Адаптер LMX: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:242 (mdns: mdns_query_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-242) · [Адаптер LMX: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4923)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

Анализ record A, возвращает адрес IPv4 в record.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `addr` | `@struct_sockaddr_in` | Принимает адрес IPv4/IPv6, декодированный из DNS-записи. † |

**Тип результата LMX:** `@struct_sockaddr_in`.

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

**Нативный результат:** `struct sockaddr_in *`.

**Форма вызова [`mdns_record_parse_a`](../net.lm2#L4824):**

```lm2
net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
```

<a id="worked-capi_a74f2a5478d19ca2"></a>
**Пример на LMX · `mdns_record_parse_a`**

Сохраним адрес, возвращённый `mdns_record_parse_a`, и проверим его перед обращением к данным.

```lm2
@net\discovery\mdns\struct_sockaddr_in: address := net\discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация в заголовке:** [mdns.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1536) · [Адаптер LMX: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

Источник: [mdns.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810) · [mdns.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810) · [mdns.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-314) · [Адаптер LMX: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:316 (mdns: mdns_record_parse_a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-316) · [Адаптер LMX: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4810)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

Анализ record AAAA, возвращает IPv6-адрес в record.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `addr` | `@struct_sockaddr_in6` | Принимает адрес IPv4/IPv6, декодированный из DNS-записи. † |

**Тип результата LMX:** `@struct_sockaddr_in6`.

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

**Нативный результат:** `struct sockaddr_in6 *`.

**Форма вызова [`mdns_record_parse_aaaa`](../net.lm2#L4843):**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
```

**Реализация в заголовке:** [mdns.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1549) · [Адаптер LMX: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)

Источник: [mdns.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829) · [mdns.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829) · [mdns.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:321 (mdns: mdns_record_parse_aaaa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4829)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

function анализа record

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `strbuffer` | `@char` | Целевой рабочий буфер для развёрнутого DNS-имени из записи. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

**Нативный результат:** `mdns_string_t`.

**Форма вызова [`mdns_record_parse_ptr`](../net.lm2#L4783):**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Разобрать record PTR, возвращает имя в record.

</details>

**Реализация в заголовке:** [mdns.h:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1504) · [Адаптер LMX: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)

Источник: [mdns.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767) · [mdns.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767) · [mdns.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:306 (mdns: mdns_record_parse_ptr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-306) · [Адаптер LMX: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4767)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `strbuffer` | `@char` | Целевой рабочий буфер для развёрнутого DNS-имени из записи. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_record_srv_t`.

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

**Нативный результат:** `mdns_record_srv_t`.

**Форма вызова [`mdns_record_parse_srv`](../net.lm2#L4763):**

```lm2
net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

**Реализация в заголовке:** [mdns.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1514) · [Адаптер LMX: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)

Источник: [mdns.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-309) · [Адаптер LMX: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747) · [mdns.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-311) · [Адаптер LMX: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747) · [mdns.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-309) · [Адаптер LMX: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:311 (mdns: mdns_record_parse_srv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-311) · [Адаптер LMX: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4747)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `records` | `@mdns_record_txt_t` | Целевой массив для разобранных полей ключ/значение TXT. † |
| `capacity` | `size_t` | Вместимость целевого массива полей TXT в записях. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_record_parse_txt`](../net.lm2#L4805):**

```lm2
net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
```

**Реализация в заголовке:** [mdns.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1562) · [Адаптер LMX: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)

Источник: [mdns.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788) · [mdns.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788) · [mdns.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:327 (mdns: mdns_record_parse_txt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4788)


<a id="method-capi_bc34ebced1b41a21"></a>
## `mdns_record_update_rclass_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `record` | `@mdns_record_t` | Ресурсная запись DNS с именем, типом, классом, временем жизни и полезными данными соответствующего типа. † |
| `rclass` | `uint16_t` | Класс записи DNS и используемые пакетом флаговые биты класса mDNS. † |
| `ttl` | `uint32_t` | Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни. † |

```c
static inline void mdns_record_update_rclass_ttl ( mdns_record_t * record , uint16_t rclass , uint32_t ttl )
```

**Нативный результат:** `void`.

**Форма вызова [`mdns_record_update_rclass_ttl`](../net.lm2#L5355):**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
```

**Реализация в заголовке:** [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)

Источник: [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:1287 (mdns: mdns_record_update_rclass_ttl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287) · [Адаптер LMX: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5347)


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `from` | `const: @struct_sockaddr` | Адрес сокета отправителя, передаваемый обработчикам принятого DNS-пакета. † |
| `addrlen` | `size_t` | Размер структуры адреса сокета отправителя в байтах. † |
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `@size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `type` | `mdns_entry_type_t` | Разбираемый раздел DNS-пакета: question, answer, authority или additional. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |
| `records` | `size_t` | Число DNS-записей для разбора в текущем разделе пакета. † |
| `callback` | `mdns_record_callback_fn` | Обработчик вопросов и ресурсных записей DNS, найденных в принятых пакетах. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_records_parse ( int sock , const struct sockaddr * from , size_t addrlen , const void * buffer , size_t size , size_t * offset , mdns_entry_type_t type , uint16_t query_id , size_t records , mdns_record_callback_fn callback , void * user_data )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_records_parse`](../net.lm2#L5190):**

```lm2
net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
```

**Реализация в заголовке:** [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)

Источник: [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:776 (mdns: mdns_records_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776) · [Адаптер LMX: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5161)


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |

```c
static inline void mdns_socket_close ( int sock )
```

**Нативный результат:** `void`.

**Форма вызова [`mdns_socket_close`](../net.lm2#L4531):**

```lm2
net\discovery\mdns\mdns_socket_close(input_sock)
```

<a id="worked-capi_3fddaf01b5767298"></a>
**Пример на LMX · `mdns_socket_close`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    net\discovery\mdns\mdns_socket_close(sock)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mdns_socket_close`.

**Реализация в заголовке:** [mdns.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-515) · [Адаптер LMX: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)

Источник: [mdns.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-211) · [Адаптер LMX: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526) · [mdns.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-213) · [Адаптер LMX: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526) · [mdns.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-211) · [Адаптер LMX: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:213 (mdns: mdns_socket_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-213) · [Адаптер LMX: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4526)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `callback` | `mdns_record_callback_fn` | Обработчик вопросов и ресурсных записей DNS, найденных в принятых пакетах. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_socket_listen ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_socket_listen`](../net.lm2#L4982):**

```lm2
net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
```

**Реализация в заголовке:** [mdns.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

Источник: [mdns.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950) · [mdns.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-215) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:220 (mdns: mdns_socket_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-220) · [Адаптер LMX: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4950)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

mDNS/DNS-SD публичный API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `const: @struct_sockaddr_in` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_open_ipv4`](../net.lm2#L5402):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Откройте и настройте socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

</details>

**Реализация в заголовке:** [mdns.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-387) · [Адаптер LMX: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)

Источник: [mdns.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395) · [mdns.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395) · [mdns.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-177) · [Адаптер LMX: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:185 (mdns: mdns_socket_open_ipv4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-185) · [Адаптер LMX: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5395)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `const: @struct_sockaddr_in6` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_open_ipv6`](../net.lm2#L5417):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
```

**Реализация в заголовке:** [mdns.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-451) · [Адаптер LMX: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)

Источник: [mdns.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407) · [mdns.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407) · [mdns.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-195) · [Адаптер LMX: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:201 (mdns: mdns_socket_open_ipv6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-201) · [Адаптер LMX: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5407)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `saddr` | `const: @struct_sockaddr_in` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_setup_ipv4`](../net.lm2#L5139):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
```

<a id="worked-capi_f95f9e332768de1b"></a>
**Пример на LMX · `mdns_socket_setup_ipv4`**

Сверим ответ `mdns_socket_setup_ipv4` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := net\discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [mdns.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-399) · [Адаптер LMX: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)

Источник: [mdns.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127) · [mdns.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-193) · [Адаптер LMX: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127) · [mdns.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-187) · [Адаптер LMX: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:193 (mdns: mdns_socket_setup_ipv4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-193) · [Адаптер LMX: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5127)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `saddr` | `const: @struct_sockaddr_in6` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_setup_ipv6`](../net.lm2#L5156):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
```

**Реализация в заголовке:** [mdns.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)

Источник: [mdns.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-203) · [Адаптер LMX: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144) · [mdns.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-209) · [Адаптер LMX: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144) · [mdns.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-203) · [Адаптер LMX: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:209 (mdns: mdns_socket_setup_ipv6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-209) · [Адаптер LMX: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5144)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer_lhs` | `const: @` | Один из DNS-пакетов с закодированным сравниваемым именем. † |
| `size_lhs` | `size_t` | Доступный размер соответствующего DNS-пакета в байтах. † |
| `ofs_lhs` | `@size_t` | Позиция соответствующего закодированного DNS-имени, продвигаемая при сравнении его меток. † |
| `buffer_rhs` | `const: @` | Один из DNS-пакетов с закодированным сравниваемым именем. † |
| `size_rhs` | `size_t` | Доступный размер соответствующего DNS-пакета в байтах. † |
| `ofs_rhs` | `@size_t` | Позиция соответствующего закодированного DNS-имени, продвигаемая при сравнении его меток. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_string_equal`](../net.lm2#L4707):**

```lm2
net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
```

**Реализация в заголовке:** [mdns.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-583) · [Адаптер LMX: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)

Источник: [mdns.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689) · [mdns.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689) · [mdns.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:345 (mdns: mdns_string_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-345) · [Адаптер LMX: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4689)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

Внутренние function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `@size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

**Нативный результат:** `mdns_string_t`.

**Форма вызова [`mdns_string_extract`](../net.lm2#L4728):**

```lm2
net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
```

**Реализация в заголовке:** [mdns.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-624) · [Адаптер LMX: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)

Источник: [mdns.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712) · [mdns.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712) · [mdns.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:333 (mdns: mdns_string_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4712)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `c` | `char` | Искомый символ в переданном тексте DNS-имени. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_string_find`](../net.lm2#L4668):**

```lm2
net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
```

**Реализация в заголовке:** [mdns.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-720) · [Адаптер LMX: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)

Источник: [mdns.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:339 (mdns: mdns_string_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-339) · [Адаптер LMX: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4656)


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `name` | `const: @char` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_string_make`](../net.lm2#L5212):**

```lm2
net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
```

**Реализация в заголовке:** [mdns.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-738) · [Адаптер LMX: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

Источник: [mdns.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:349 (mdns: mdns_string_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-349) · [Адаптер LMX: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5195)

<a id="scenario-more_systems_mdns_name"></a>
**Упаковать доменное имя в формат mDNS**

Имя printer.local. передаётся как цепочка меток с длинами, а не как обычная строка. Запишем его в буфер без отправки пакета.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMdnsName:
    return: int
    run:
        [64]uchar: wire
        [64]char: decoded
        Standard\memset(@wire[0] 0 64)
        size_t: offset := 0
        @: end := net\discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
        Standard\assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
        net\discovery\mdns\mdns_string_t: name := net\discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
        Standard\assert(name\length = 14 && Standard\memcmp(name\str "printer.local." 14) = 0)
        Standard\assert(offset = 15)
        Standard\puts("mDNS name: printer.local.; wire bytes = 15")
        return: 0
```

Обратное чтение возвращает исходное имя, а смещение сдвигается ровно за завершающий нулевой байт.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bed42eb848210876"></a>
## `mdns_string_make_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `ref_offset` | `size_t` | Байтовое смещение DNS-имени от начала пакета, используемого ссылкой сжатия. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_string_make_ref ( void * data , size_t capacity , size_t ref_offset )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_string_make_ref`](../net.lm2#L5306):**

```lm2
net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
```

**Реализация в заголовке:** [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)

Источник: [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:731 (mdns: mdns_string_make_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731) · [Адаптер LMX: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5298)


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `@size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_string_skip`](../net.lm2#L4684):**

```lm2
net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
```

**Реализация в заголовке:** [mdns.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-563) · [Адаптер LMX: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)

Источник: [mdns.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:336 (mdns: mdns_string_skip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-336) · [Адаптер LMX: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4673)


<a id="method-capi_402df844843cc741"></a>
## `mdns_string_table_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

```c
static inline void mdns_string_table_add ( mdns_string_table_t * string_table , size_t offset )
```

**Нативный результат:** `void`.

**Форма вызова [`mdns_string_table_add`](../net.lm2#L5390):**

```lm2
net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
```

**Реализация в заголовке:** [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)

Источник: [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:706 (mdns: mdns_string_table_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706) · [Адаптер LMX: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5382)


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Байтовая граница закодированного DNS-пакета, просматриваемого при поиске уже сохранённого суффикса сжатия имени. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `first_length` | `size_t` | Длина в байтах первого компонента имени для поиска в таблице сжатия. † |
| `total_length` | `size_t` | Полная длина имени в байтах для поиска возможности повторного использования в таблице сжатия. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_string_table_find`](../net.lm2#L5377):**

```lm2
net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
```

**Реализация в заголовке:** [mdns.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-662) · [Адаптер LMX: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)

Источник: [mdns.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-353) · [Адаптер LMX: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:353 (mdns: mdns_string_table_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-353) · [Адаптер LMX: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5360)


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `address` | `const: @` | Адрес сокета назначения для одноадресного DNS-пакета. † |
| `address_size` | `size_t` | Длина или размер данных, на которые ссылается `address`. † |
| `buffer` | `const: @` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_unicast_send`](../net.lm2#L4877):**

```lm2
net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
```

**Реализация в заголовке:** [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)

Источник: [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Исходник C: mdns.h:810 (mdns: mdns_unicast_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810) · [Адаптер LMX: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4863)
