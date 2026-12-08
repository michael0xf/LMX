# network_extra:mdns — справка по методам

Закреплённая версия исходников: `snapshot a569c4759bd4`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `@const_mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `@const_mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменное многоадресное объявление mDNS (в качестве незапрошенного ответа) с переменным количеством record. buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки. Используйте это при запуске службы, чтобы объявить о своем instance в локальной сети.

**Нативный результат:** `int`.

**Форма вызова [`mdns_announce_multicast`](../net.lm2#L4875):**

```lm2
net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1485)

Источник: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291) · [mdns.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L287)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_announce_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `record_type` | `mdns_record_type_t` | Тип ресурсной записи DNS в вопросе или ответе. † |
| `name` | `const_char_ptr` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `name_length` | `size_t` | Длина или размер данных, на которые ссылается `name`. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_question_unicast`](../net.lm2#L5060):**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1195)

Источник: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_question_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)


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

**Форма вызова [`mdns_answer_add_record`](../net.lm2#L5029):**

```lm2
net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1229)

Источник: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)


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

**Форма вызова [`mdns_answer_add_record_header`](../net.lm2#L5038):**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1212)

Источник: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_record_header](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `records` | `@const_mdns_record_t` | Исходный массив описаний ресурсных записей DNS. † |
| `record_count` | `size_t` | Число описаний ресурсных записей в переданном массиве. † |
| `rclass` | `uint16_t` | Класс записи DNS и используемые пакетом флаговые биты класса mDNS. † |
| `ttl` | `uint32_t` | Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_answer_add_txt_record`](../net.lm2#L5084):**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1299)

Источник: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_add_txt_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `records` | `@const_mdns_record_t` | Исходный массив описаний ресурсных записей DNS. † |
| `record_count` | `size_t` | Число описаний ресурсных записей в переданном массиве. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mdns_answer_get_record_count`](../net.lm2#L5134):**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1349)

Источник: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_get_record_count](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `@const_mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `@const_mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |
| `rclass` | `uint16_t` | Класс записи DNS и используемые пакетом флаговые биты класса mDNS. † |
| `ttl` | `uint32_t` | Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_answer_multicast_rclass_ttl`](../net.lm2#L4848):**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1427)

Источник: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_answer_multicast_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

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

Получайте одноадресные ответы на DNS-SD , отправленные с помощью mdns_discovery_send. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_discovery_recv`](../net.lm2#L4784):**

```lm2
net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-879)

Источник: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232) · [mdns.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L228)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_discovery_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_discovery_send ( int sock )
```

Отправьте многоадресный запрос DNS-SD reqeuest на данный socket, чтобы обнаружить доступные службы. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mdns_discovery_send`](../net.lm2#L4379):**

```lm2
net\discovery\mdns\mdns_discovery_send(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-874)

Источник: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226) · [mdns.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L223)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_discovery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rawdata` | `const_void_ptr` | Исходные байты DNS-пакета с закодированной последовательностью меток. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `mdns_string_pair_t`.

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Нативный результат:** `mdns_string_pair_t`.

**Форма вызова [`mdns_get_next_substring`](../net.lm2#L4564):**

```lm2
net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-529)

Источник: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_get_next_substring](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `@const_mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `@const_mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменное многоадресное объявление mDNS. Используйте это на стороне службы для удаления ресурса из локальной сети. record должны быть идентичны соответствующему объявлению.

**Нативный результат:** `int`.

**Форма вызова [`mdns_goodbye_multicast`](../net.lm2#L4889):**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1494)

Источник: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298) · [mdns.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L295)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_goodbye_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)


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

**Форма вызова [`mdns_htonl`](../net.lm2#L5122):**

```lm2
net\discovery\mdns\mdns_htonl(input_data input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-380)

Источник: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_htonl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)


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

**Форма вызова [`mdns_htons`](../net.lm2#L5110):**

```lm2
net\discovery\mdns\mdns_htons(input_data input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-373)

Источник: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_htons](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)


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

**Форма вызова [`mdns_is_string_ref`](../net.lm2#L5233):**

```lm2
net\discovery\mdns\mdns_is_string_ref(input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-524)

Источник: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_is_string_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_multicast_send`](../net.lm2#L4679):**

```lm2
net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-819)

Источник: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_multicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `query` | `@const_mdns_query_t` | Массив DNS-вопросов с типом записи и именем в каждом элементе. † |
| `count` | `size_t` | Число DNS-вопросов в массиве запросов. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

Отправьте многоадресный запрос mDNS на указанный socket для заданных имен служб. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Каждый дополнительный запрос имени службы состоит из тройки — type record (mdns_record_type_t), pointer string имени (const char*) и длины имени (size_t). Список переменных argument должен завершаться record type 0. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mdns_multiquery_send`](../net.lm2#L4929):**

```lm2
net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1074)

Источник: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254) · [mdns.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L245)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_multiquery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Исходный адрес целого числа в сетевом порядке байтов. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mdns_ntohl`](../net.lm2#L4367):**

```lm2
net\discovery\mdns\mdns_ntohl(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-366)

Источник: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_ntohl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Исходный адрес целого числа в сетевом порядке байтов. † |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

Реализации

**Нативный результат:** `uint16_t`.

**Форма вызова [`mdns_ntohs`](../net.lm2#L4358):**

```lm2
net\discovery\mdns\mdns_ntohs(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-359)

Источник: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359) · [mdns.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L356)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_ntohs](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `@const_mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `@const_mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменный многоадресный ответ на запрос mDNS на любой вопрос с переменным количеством record. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_answer_multicast`](../net.lm2#L4905):**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1476)

Источник: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283) · [mdns.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L278)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_answer_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `address` | `const_void_ptr` | Адрес сокета назначения для одноадресного DNS-пакета. † |
| `address_size` | `size_t` | Длина или размер данных, на которые ссылается `address`. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |
| `record_type` | `mdns_record_type_t` | Тип ресурсной записи DNS в вопросе или ответе. † |
| `name` | `const_char_ptr` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `name_length` | `size_t` | Длина или размер данных, на которые ссылается `name`. † |
| `answer` | `mdns_record_t` | Основная запись DNS-ответа с именем, типом и данными соответствующего типа. † |
| `authority` | `@const_mdns_record_t` | Массив DNS-записей раздела authority. † |
| `authority_count` | `size_t` | Количество элементов `authority`. † |
| `additional` | `@const_mdns_record_t` | Массив дополнительных DNS-записей раздела additional. † |
| `additional_count` | `size_t` | Количество элементов `additional`. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Отправьте переменный одноадресный ответ на запрос mDNS на любой вопрос с переменным количеством record на указанный адрес. Используйте верхний bit field class запроса (MDNS_UNICAST_RESPONSE) в полученном запросе, чтобы определить, должен ли ответ быть отправлен одноадресно (bit установлен) или многоадресно (bit не установлен). buffer должен быть выровнен по bit 32. type и имя record должны соответствовать данным из полученного запроса. Возвращает 0 в случае успеха или <0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_answer_unicast`](../net.lm2#L4737):**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1363)

Источник: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272) · [mdns.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L266)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_answer_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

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

Получайте одноадресные ответы на запрос mDNS, отправленный с помощью mdns_[multi]query_send, при необходимости отфильтровывая любые ответы, не соответствующие данному запросу ID. Установите для запроса ID значение 0, чтобы проанализировать все ответы, даже если он не соответствует запросу ID, установленному в конкретном запросе. Любые данные будут переданы в данный callback для анализа. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных ответов.

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_query_recv`](../net.lm2#L4820):**

```lm2
net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1128)

Источник: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263) · [mdns.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L257)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `type` | `mdns_record_type_t` | Запрашиваемый тип ресурсной записи DNS. † |
| `name` | `const_char_ptr` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `query_id` | `uint16_t` | Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

Отправьте многоадресный запрос mDNS на указанный socket для данного имени службы. Предоставленный buffer будет использоваться для построения packet запроса и должен быть выровнен по bit 32. Для запроса ID можно установить ненулевое значение для фильтрации ответов, однако в RFC указано, что для запроса ID должно быть установлено значение 0 для многоадресных запросов. Запрос запросит одноадресный ответ, если socket привязан к временному порту, или многоадресный ответ, если socket mDNS привязан к порту 5353. Возвращает использованный запрос ID или <0 в случае ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mdns_query_send`](../net.lm2#L4763):**

```lm2
net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1064)

Источник: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242) · [mdns.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L235)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_query_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `addr` | `@struct_sockaddr_in` | Принимает адрес IPv4/IPv6, декодированный из DNS-записи. † |

**Тип результата LMX:** `@struct_sockaddr_in`.

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

Анализ record A, возвращает адрес IPv4 в record.

**Нативный результат:** `struct sockaddr_in *`.

**Форма вызова [`mdns_record_parse_a`](../net.lm2#L4646):**

```lm2
net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1536)

Источник: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316) · [mdns.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L314)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_a](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `addr` | `@struct_sockaddr_in6` | Принимает адрес IPv4/IPv6, декодированный из DNS-записи. † |

**Тип результата LMX:** `@struct_sockaddr_in6`.

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

Анализ record AAAA, возвращает IPv6-адрес в record.

**Нативный результат:** `struct sockaddr_in6 *`.

**Форма вызова [`mdns_record_parse_aaaa`](../net.lm2#L4665):**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1549)

Источник: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321) · [mdns.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L319)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_aaaa](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `strbuffer` | `@char` | Целевой рабочий буфер для развёрнутого DNS-имени из записи. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

function анализа record

Разобрать record PTR, возвращает имя в record.

**Нативный результат:** `mdns_string_t`.

**Форма вызова [`mdns_record_parse_ptr`](../net.lm2#L4605):**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1504)

Источник: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306) · [mdns.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L302)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_ptr](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `strbuffer` | `@char` | Целевой рабочий буфер для развёрнутого DNS-имени из записи. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_record_srv_t`.

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Анализирует record SRV, возвращает приоритет, вес, порт и имя в record.

**Нативный результат:** `mdns_record_srv_t`.

**Форма вызова [`mdns_record_parse_srv`](../net.lm2#L4585):**

```lm2
net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1514)

Источник: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311) · [mdns.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L309)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_srv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `length` | `size_t` | Длина данных записи в байтах по переданному смещению в пакете. † |
| `records` | `@mdns_record_txt_t` | Целевой массив для разобранных полей ключ/значение TXT. † |
| `capacity` | `size_t` | Вместимость целевого массива полей TXT в записях. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

Анализирует record TXT, возвращает количество проанализированных record ключ=значение и сохраняет пары ключ-значение в предоставленном buffer.

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_record_parse_txt`](../net.lm2#L4627):**

```lm2
net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1562)

Источник: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327) · [mdns.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L324)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_parse_txt](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)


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

**Форма вызова [`mdns_record_update_rclass_ttl`](../net.lm2#L5147):**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-1287)

Источник: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_record_update_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `from` | `@const_struct_sockaddr` | Адрес сокета отправителя, передаваемый обработчикам принятого DNS-пакета. † |
| `addrlen` | `size_t` | Размер структуры адреса сокета отправителя в байтах. † |
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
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

**Форма вызова [`mdns_records_parse`](../net.lm2#L4991):**

```lm2
net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-776)

Источник: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_records_parse](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |

```c
static inline void mdns_socket_close ( int sock )
```

Закройте socket, открытый с помощью mdns_socket_open_ipv4 и mdns_socket_open_ipv6.

**Нативный результат:** `void`.

**Форма вызова [`mdns_socket_close`](../net.lm2#L4388):**

```lm2
net\discovery\mdns\mdns_socket_close(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-515)

Источник: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213) · [mdns.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L211)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_close](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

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

Прослушивайте входящие запросы многоадресной рассылки DNS-SD  и mDNS. socket должен был быть открыт на порту MDNS_PORT с помощью одной из function открытия или настройки socket mdns. buffer должен быть выровнен по bit 32. Анализ прекращается, когда callback возвращает ненулевое значение. Возвращает количество проанализированных запросов.

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_socket_listen`](../net.lm2#L4796):**

```lm2
net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-983)

Источник: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220) · [mdns.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L215)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_listen](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `@const_struct_sockaddr_in` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )
```

mDNS/DNS-SD публичный API

Откройте и настройте socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_open_ipv4`](../net.lm2#L5189):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-387)

Источник: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185) · [mdns.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L177)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_open_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `saddr` | `@const_struct_sockaddr_in6` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

Откройте и настройте socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_open_ipv6`](../net.lm2#L5203):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-451)

Источник: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201) · [mdns.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_open_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `saddr` | `@const_struct_sockaddr_in` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

Настройте уже открытый socket IPv4 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для INADDR_ANY. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_setup_ipv4`](../net.lm2#L4945):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-399)

Источник: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193) · [mdns.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L187)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_setup_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `saddr` | `@const_struct_sockaddr_in6` | Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

Настройте уже открытый socket IPv6 для mDNS/DNS-SD. . Чтобы привязать socket к определенному интерфейсу, передайте соответствующий адрес socket в saddr, в противном случае передайте null pointer для in6addr_any. Для отправки одноразовых запросов и запросов на обнаружение передайте null pointer или установите 0 в качестве порта, чтобы назначить случайный эфемерный порт уровня пользователя. Чтобы запустить службу обнаружения, прослушивающую входящие открытия и запросы, вы должны установить MDNS_PORT в качестве порта.

**Нативный результат:** `int`.

**Форма вызова [`mdns_socket_setup_ipv6`](../net.lm2#L4961):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-463)

Источник: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209) · [mdns.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L203)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_socket_setup_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer_lhs` | `const_void_ptr` | Один из DNS-пакетов с закодированным сравниваемым именем. † |
| `size_lhs` | `size_t` | Доступный размер соответствующего DNS-пакета в байтах. † |
| `ofs_lhs` | `@size_t` | Позиция соответствующего закодированного DNS-имени, продвигаемая при сравнении его меток. † |
| `buffer_rhs` | `const_void_ptr` | Один из DNS-пакетов с закодированным сравниваемым именем. † |
| `size_rhs` | `size_t` | Доступный размер соответствующего DNS-пакета в байтах. † |
| `ofs_rhs` | `@size_t` | Позиция соответствующего закодированного DNS-имени, продвигаемая при сравнении его меток. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

Сравните, равны ли две string. Если string равны, возвращается >0, а переменные offset обновляются до конца соответствующих string. Если string не равны, возвращается 0, а переменные offset не обновляются.

**Нативный результат:** `int`.

**Форма вызова [`mdns_string_equal`](../net.lm2#L4531):**

```lm2
net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-583)

Источник: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345) · [mdns.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L341)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_equal](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `@size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |

**Тип результата LMX:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

Внутренние function

**Нативный результат:** `mdns_string_t`.

**Форма вызова [`mdns_string_extract`](../net.lm2#L4550):**

```lm2
net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-624)

Источник: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333) · [mdns.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L330)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_extract](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `c` | `char` | Искомый символ в переданном тексте DNS-имени. † |
| `offset` | `size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_string_find`](../net.lm2#L4494):**

```lm2
net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-720)

Источник: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Доступная вместимость целевого или рабочего буфера в байтах. † |
| `data` | `@` | Текущая позиция записи в DNS-пакете для следующего закодированного поля. † |
| `name` | `const_char_ptr` | DNS-имя сервиса или узла для кодирования в вопросе или записи. † |
| `length` | `size_t` | Длина переданного DNS-имени или текста в байтах. † |
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |

**Тип результата LMX:** `@`.

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Нативный результат:** `void *`.

**Форма вызова [`mdns_string_make`](../net.lm2#L5011):**

```lm2
net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-738)

Источник: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_make](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)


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

**Форма вызова [`mdns_string_make_ref`](../net.lm2#L5098):**

```lm2
net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-731)

Источник: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_make_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |
| `offset` | `@size_t` | Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_string_skip`](../net.lm2#L4508):**

```lm2
net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-563)

Источник: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_skip](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)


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

**Форма вызова [`mdns_string_table_add`](../net.lm2#L5178):**

```lm2
net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-706)

Источник: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_table_add](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета. † |
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `capacity` | `size_t` | Байтовая граница закодированного DNS-пакета, просматриваемого при поиске уже сохранённого суффикса сжатия имени. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `first_length` | `size_t` | Длина в байтах первого компонента имени для поиска в таблице сжатия. † |
| `total_length` | `size_t` | Полная длина имени в байтах для поиска возможности повторного использования в таблице сжатия. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mdns_string_table_find`](../net.lm2#L5167):**

```lm2
net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-662)

Источник: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_string_table_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет UDP для запросов, ответов или приёма пакетов multicast DNS. † |
| `address` | `const_void_ptr` | Адрес сокета назначения для одноадресного DNS-пакета. † |
| `address_size` | `size_t` | Длина или размер данных, на которые ссылается `address`. † |
| `buffer` | `const_void_ptr` | Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета. † |
| `size` | `size_t` | Доступная длина закодированного DNS-пакета в байтах. † |

**Тип результата LMX:** `int`.

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`mdns_unicast_send`](../net.lm2#L4697):**

```lm2
net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=ru#line-810)

Источник: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Многоадресный DNS](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%B0%D0%B4%D1%80%D0%B5%D1%81%D0%BD%D1%8B%D0%B9_DNS) · [Репозиторий: mdns: mdns_unicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)
