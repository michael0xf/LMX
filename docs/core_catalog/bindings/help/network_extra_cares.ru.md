# network_extra:cares — справка по методам

Закреплённая версия исходников: `1.34.9`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `ares_inet_pton`

Получим из системы константу `AF_INET` для IPv4. Передадим строку C `127.0.0.1` и буфер на четыре байта.

```lm2
ParseLoopback:
    int: family
    const: @char: address
    @: bytes
    return: int
    run:
        return: net\dns\cares\ares_inet_pton(family address bytes)
```

При результате 1 буфер содержит байты `[127, 0, 0, 1]` в сетевом порядке.

[`ares_inet_pton`](#method-capi_fff5ee4c01044ed1)

## Практические примеры

- [Собрать и разобрать DNS-вопрос без сети](#scenario-more_systems_cares_dns_packet)

## Примеры вызовов

[`ares_create_query`](#worked-capi_d3385e7b78e22336) · [`ares_destroy`](#worked-capi_792ff55d21c6ae27) · [`ares_dns_class_tostr`](#worked-capi_879a54335204b2d6) · [`ares_dns_record_create`](#worked-capi_d7c7020a8feffb51)

[`ares_dns_record_destroy`](#worked-capi_3a08efdb6d63d01c) · [`ares_dns_record_query_cnt`](#worked-capi_4218afbeac84ae3a) · [`ares_dns_record_query_set_name`](#worked-capi_7b3036322d12205c) · [`ares_dns_record_query_set_type`](#worked-capi_e1adc67dd016803f)

[`ares_dns_record_set_id`](#worked-capi_94a9d522015c7d62) · [`ares_dns_rr_get_ttl`](#worked-capi_4226932c0c050588) · [`ares_inet_ntop`](#worked-capi_2a1d5121729b5dcd) · [`ares_library_init`](#worked-capi_3a55036aae11e3df)

[`ares_set_servers_csv`](#worked-capi_715108815d0e7412) · [`ares_threadsafety`](#worked-capi_a168d376a044b0de) · [`ares_version`](#worked-capi_c3ac82fe01cec1dd)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

ares_cancel() отменяет все текущие запросы/решения, которые могут происходить на данном канале. Он не убивает канал, используйте для этого ares_destroy().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_cancel`](../net.lm2#L7119):**

```lm2
net\dns\cares\ares_cancel(input_channel)
```

**Реализация C:** [ares_cancel.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=ru#line-34)

Источник: [ares_cancel.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=ru#line-29) · [ares.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-513) · [Адаптер LMX: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7113)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

Формирует двоичный запрос DNS для указанного имени и типа записи. Возвращает адрес буфера и его размер в байтах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Доменное имя, например example.com. |
| `dnsclass` | `int` | Класс записей. Для Интернета укажите 1. |
| `recordType` | `int` | Тип записи. Для адреса IPv4 укажите 1, для IPv6 — 28. |
| `id` | `ushort` | Номер запроса для сопоставления с ответом. |
| `rd` | `int` | Единица просит сервер выполнить рекурсивный поиск. |
| `buf` | `@@uchar` | Куда записать адрес пакета. Освободите его через ares_free_string. |
| `buflen` | `@int` | Куда записать длину пакета в байтах. |
| `max_udp_size` | `int` | Принимаемый размер пакета UDP в байтах. Нуль отключает расширение EDNS. |

**Тип результата LMX:** `int`.

```c
ares_create_query(name, dnsclass, recordType, id, rd, buf, buflen, max_udp_size);
```

**Форма вызова [`ares_create_query`](../typed/net.lm2#L19):**

```lm2
net\dns\cares\ares_create_query(input_name input_dnsclass input_recordType input_id input_rd input_buf input_buflen input_max_udp_size)
```

<a id="worked-capi_d3385e7b78e22336"></a>
**Пример на LMX · `ares_create_query`**

Подготовим запрос адреса IPv4 для имени example.com. Передадим это имя в строке C name. Число 1 обозначает класс Internet и тип записи A, а номер 42 позволит узнать ответ.

```lm2
int: dnsClass := 1
int: recordType := 1
ushort: queryId := 42
@uchar: packet
int: length := 0
int: status := net\dns\cares\ares_create_query(name dnsClass recordType queryId 1, @packet, @length, 0)
```

При коде 0 получим пакет длиной 29 байтов. Последний нуль отключает дополнительные поля. После работы освободите пакет через ares_free_string.

**Реализация C** [ares_create_query.c:66 (ares_create_query)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=ru#line-66)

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

**Форма вызова [`ares_destroy`](../net.lm2#L7124):**

```lm2
net\dns\cares\ares_destroy(input_channel)
```

<a id="worked-capi_792ff55d21c6ae27"></a>
**Пример на LMX · `ares_destroy`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    net\dns\cares\ares_destroy(channel)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ares_destroy`.

**Реализация C:** [ares_destroy.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=ru#line-32)

Источник: [ares.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-511) · [Адаптер LMX: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7113)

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

**Форма вызова [`ares_destroy_options`](../net.lm2#L7310):**

```lm2
net\dns\cares\ares_destroy_options(input_options)
```

**Реализация C:** [ares_options.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-37)

Источник: [ares.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:7305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7305)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

Преобразуйте IP-адрес в format PTR для in-addr.arpa или in6.arpa.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `const: @struct_ares_addr` | [in] правильно заполненная structure адреса |

**Тип результата LMX:** `@char`.

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

**Результат:** string, представляющая PTR, используйте ares_free_string(), чтобы освободить

**Форма вызова [`ares_dns_addr_to_ptr`](../net.lm2#L7281):**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(input_addr)
```

**Реализация C:** [ares_dns_record.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1496)

Источник: [ares_dns_record.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-500) · [Адаптер LMX: net.lm2:7274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7274) · [ares_dns_record.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-505) · [Адаптер LMX: net.lm2:7274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7274)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

Преобразовать имя class DNS в виде string в ares_dns_class_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `@ares_dns_class_t` | [out] pointer, передаваемый по ссылке на class записи |
| `str` | `const: @char` | [in] string для преобразования |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_class_fromstr`](../net.lm2#L6389):**

```lm2
net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
```

**Реализация C:** [ares_dns_mapping.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-678)

Источник: [ares_dns_record.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:6380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6380) · [ares_dns_record.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-467) · [Адаптер LMX: net.lm2:6380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6380)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

Строковое представление class DNS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qclass` | `ares_dns_class_t` | [in] DNS class |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

**Результат:** string

**Форма вызова [`ares_dns_class_tostr`](../net.lm2#L5520):**

```lm2
net\dns\cares\ares_dns_class_tostr(input_qclass)
```

<a id="worked-capi_879a54335204b2d6"></a>
**Пример на LMX · `ares_dns_class_tostr`**

Сохраним адрес, возвращённый `ares_dns_class_tostr`, и проверим его перед обращением к данным.

```lm2
const: @char: address := net\dns\cares\ares_dns_class_tostr(qclass)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [ares_dns_mapping.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-251)

Источник: [ares_dns_record.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-433) · [Адаптер LMX: net.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5513) · [ares_dns_record.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-438) · [Адаптер LMX: net.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5513)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

Строковое представление DNS OpCode

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

**Результат:** string

**Форма вызова [`ares_dns_opcode_tostr`](../net.lm2#L5552):**

```lm2
net\dns\cares\ares_dns_opcode_tostr(input_opcode)
```

**Реализация C:** [ares_dns_mapping.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-268)

Источник: [ares_dns_record.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-440) · [Адаптер LMX: net.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5545) · [ares_dns_record.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-445) · [Адаптер LMX: net.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5545)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть наилучшее соответствие datatype для интерпретации record parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `ushort` | [in] Опция Ключ/parameter |

**Тип результата LMX:** `ares_dns_opt_datatype_t`.

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

**Результат:** datatype

**Форма вызова [`ares_dns_opt_get_datatype`](../net.lm2#L5900):**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
```

**Реализация C:** [ares_dns_mapping.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-830)

Источник: [ares_dns_record.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-508) · [Адаптер LMX: net.lm2:5890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5890) · [ares_dns_record.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-517) · [Адаптер LMX: net.lm2:5890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5890)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

Расширения опций/parameter для некоторых RR могут быть несколько непрозрачными, это помогает вернуть имя, если опция известна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ, связанный с опциями/parameter |
| `opt` | `ushort` | [in] Опция Ключ/parameter |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

**Результат:** имя или NULL, если неизвестно.

**Форма вызова [`ares_dns_opt_get_name`](../net.lm2#L5914):**

```lm2
net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
```

**Реализация C:** [ares_dns_mapping.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-903)

Источник: [ares_dns_record.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-519) · [Адаптер LMX: net.lm2:5904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5904) · [ares_dns_record.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-526) · [Адаптер LMX: net.lm2:5904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5904)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

Разберите полное сообщение DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const: @uchar` | [in] pointer на byte, подлежащие анализу |
| `buf_len` | `size_t` | [in] Длина предоставленного буфера |
| `flags` | `uint` | [in] flag, определяющие способ анализа сообщения. |
| `dnsrec` | `@@ares_dns_record_t` | [out] pointer, передаваемый по ссылке для нового object record DNS, который должен быть вызван вызывающим object с помощью ares_dns_record_destroy(). |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_parse`](../net.lm2#L5988):**

```lm2
net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
```

**Реализация C:** [ares_dns_parse.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=ru#line-1338)

Источник: [ares_dns_record.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1079) · [Адаптер LMX: net.lm2:5974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5974) · [ares_dns_record.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1088) · [Адаптер LMX: net.lm2:5974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5974)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

Преобразуйте любой действительный IP-адрес (ipv4 или ipv6) в структуру ares_addr и верните начальный pointer адреса сетевого byte order и длину адреса (4 или 16).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipaddr` | `const: @char` | [in] ASCII строковая форма IP-адреса |
| `addr` | `@struct_ares_addr` | [in,out] Необходимо установить member "family" на один из входов AF_UNSPEC, AF_INET, AF_INET6 on. |
| `out_len` | `@size_t` | [out] Длина адреса в двоичной форме |

**Тип результата LMX:** `const: @`.

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

**Результат:** pointer на начало двоичного адреса или NULL в случае ошибки.

**Форма вызова [`ares_dns_pton`](../net.lm2#L5931):**

```lm2
net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
```

**Реализация C:** [ares_hosts_file.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=ru#line-103)

Источник: [ares_dns_record.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-487) · [Адаптер LMX: net.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5919) · [ares_dns_record.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-497) · [Адаптер LMX: net.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

Преобразование кода ответа DNS в виде string в ares_dns_rcode_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rcode` | `ares_dns_rcode_t` | [in] Код ответа для конвертации |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rcode_tostr`](../net.lm2#L5584):**

```lm2
net\dns\cares\ares_dns_rcode_tostr(input_rcode)
```

**Реализация C:** [ares_dns_mapping.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-917)

Источник: [ares_dns_record.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-480) · [Адаптер LMX: net.lm2:5577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5577) · [ares_dns_record.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-485) · [Адаптер LMX: net.lm2:5577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5577)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

Преобразование type record DNS в виде string в ares_dns_rec_type_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qtype` | `@ares_dns_rec_type_t` | [out] pointer, передаваемый по ссылке на type записи записи |
| `str` | `const: @char` | [in] string для преобразования |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

**Результат:** ARES_TRUE об успехе

**Форма вызова [`ares_dns_rec_type_fromstr`](../net.lm2#L6403):**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
```

**Реализация C:** [ares_dns_mapping.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-707)

Источник: [ares_dns_record.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-470) · [Адаптер LMX: net.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6394) · [ares_dns_record.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6394)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

Строковое представление type record DNS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

**Результат:** string

**Форма вызова [`ares_dns_rec_type_tostr`](../net.lm2#L5606):**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(input_type)
```

**Реализация C:** [ares_dns_mapping.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-204)

Источник: [ares_dns_record.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-426) · [Адаптер LMX: net.lm2:5599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5599) · [ares_dns_record.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-431) · [Адаптер LMX: net.lm2:5599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5599)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

Создайте новый object record DNS.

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_create`](../net.lm2#L7013):**

```lm2
net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
```

<a id="worked-capi_d7c7020a8feffb51"></a>
**Пример на LMX · `ares_dns_record_create`**

Вызовем `ares_dns_record_create` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_create(dnsrec id flags opcode rcode)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [ares_dns_record.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-52)

Источник: [ares_dns_record.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:6996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6996) · [ares_dns_record.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-587) · [Адаптер LMX: net.lm2:6996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6996)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

Уничтожить object record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_dns_record_destroy`](../net.lm2#L7139):**

```lm2
net\dns\cares\ares_dns_record_destroy(input_dnsrec)
```

<a id="worked-capi_3a08efdb6d63d01c"></a>
**Пример на LMX · `ares_dns_record_destroy`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    net\dns\cares\ares_dns_record_destroy(dnsrec)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ares_dns_record_destroy`.

**Реализация C:** [ares_dns_record.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-223)

Источник: [ares_dns_record.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-593) · [Адаптер LMX: net.lm2:7134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7134) · [ares_dns_record.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-597) · [Адаптер LMX: net.lm2:7134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7134)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

Дублируйте полное сообщение DNS. При этом не копируются внутренние элементы (например, возможность уменьшения ttl).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |

**Тип результата LMX:** `@ares_dns_record_t`.

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

**Результат:** дублированный object record DNS или NULL из-за нехватки memory.

**Форма вызова [`ares_dns_record_duplicate`](../net.lm2#L7195):**

```lm2
net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
```

**Реализация C:** [ares_dns_record.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1695)

Источник: [ares_dns_record.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1104) · [Адаптер LMX: net.lm2:7188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7188) · [ares_dns_record.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1111) · [Адаптер LMX: net.lm2:7188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7188)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

Получите flag record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

**Результат:** Один или несколько \ares_dns_flags_t

**Форма вызова [`ares_dns_record_get_flags`](../net.lm2#L7217):**

```lm2
net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
```

**Реализация C:** [ares_dns_record.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-109)

Источник: [ares_dns_record.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-616) · [Адаптер LMX: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7210) · [ares_dns_record.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-622) · [Адаптер LMX: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7210)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

Получите запрос DNS ID

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

**Результат:** DNS идентификатор запроса

**Форма вызова [`ares_dns_record_get_id`](../net.lm2#L7224):**

```lm2
net\dns\cares\ares_dns_record_get_id(input_dnsrec)
```

**Реализация C:** [ares_dns_record.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-92)

Источник: [ares_dns_record.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-599) · [Адаптер LMX: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7210) · [ares_dns_record.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-605) · [Адаптер LMX: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7210)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

Получить OpCode record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ares_dns_opcode_t`.

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

**Результат:** код операции

**Форма вызова [`ares_dns_record_get_opcode`](../net.lm2#L7173):**

```lm2
net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
```

**Реализация C:** [ares_dns_record.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-117)

Источник: [ares_dns_record.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-624) · [Адаптер LMX: net.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7166) · [ares_dns_record.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-630) · [Адаптер LMX: net.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7166)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

Получить RCode record DNS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `ares_dns_rcode_t`.

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

**Результат:** rcode

**Форма вызова [`ares_dns_record_get_rcode`](../net.lm2#L7184):**

```lm2
net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
```

**Реализация C:** [ares_dns_record.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-125)

Источник: [ares_dns_record.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-632) · [Адаптер LMX: net.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7177) · [ares_dns_record.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-638) · [Адаптер LMX: net.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7177)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

Добавьте запрос к record DNS. Обычно record содержит только запрос 1. Большинство серверов DNS отклоняют запросы, содержащие более 1 вопросов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `name` | `const: @char` | [in] Имя/имя хоста запроса |
| `qtype` | `ares_dns_rec_type_t` | [in] type запроса |
| `qclass` | `ares_dns_class_t` | [in] class запроса (обычно ARES_CLASS_IN) |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_add`](../net.lm2#L6453):**

```lm2
net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
```

**Реализация C:** [ares_dns_record.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-252)

Источник: [ares_dns_record.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-640) · [Адаптер LMX: net.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6439) · [ares_dns_record.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-649) · [Адаптер LMX: net.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6439)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

Получите количество запросов в record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

**Результат:** количество запросов

**Форма вызова [`ares_dns_record_query_cnt`](../net.lm2#L7206):**

```lm2
net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
```

<a id="worked-capi_4218afbeac84ae3a"></a>
**Пример на LMX · `ares_dns_record_query_cnt`**

Сверим ответ `ares_dns_record_query_cnt` с контрольным значением `expected` того же типа.

```lm2
size_t: observed := net\dns\cares\ares_dns_record_query_cnt(dnsrec)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [ares_dns_record.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-244)

Источник: [ares_dns_record.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-680) · [Адаптер LMX: net.lm2:7199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7199) · [ares_dns_record.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-685) · [Адаптер LMX: net.lm2:7199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7199)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

Получите данные о запросе по предоставленному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index запроса |
| `name` | `const: @@char` | [out] Опционально.  Возвращает имя, при необходимости может передаваться NULL. Этот pointer станет недействительным при любом вызове ares_dns_record_query_set_name(). |
| `qtype` | `@ares_dns_rec_type_t` | [out] Опционально.  Возвращает type record, может передаваться NULL. |
| `qclass` | `@ares_dns_class_t` | [out] Опционально.  Возвращает class, может передавать NULL. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_get`](../net.lm2#L6781):**

```lm2
net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
```

**Реализация C:** [ares_dns_record.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-323)

Источник: [ares_dns_record.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-687) · [Адаптер LMX: net.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6765) · [ares_dns_record.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-698) · [Адаптер LMX: net.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6765)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

Замените название вопроса на новое. Это можно использовать при выполнении поиска с псевдонимами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `idx` | `size_t` | [in] index вопроса (обычно 0) |
| `name` | `const: @char` | [in] Имя для замены. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_name`](../net.lm2#L6486):**

```lm2
net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
```

<a id="worked-capi_7b3036322d12205c"></a>
**Пример на LMX · `ares_dns_record_query_set_name`**

Вызовем `ares_dns_record_query_set_name` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_name(dnsrec idx name)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что это сделает недействительным pointer имени, возвращаемый функцией ares_dns_record_query_get().

</details>

**Реализация C:** [ares_dns_record.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-283)

Источник: [ares_dns_record.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-654) · [Адаптер LMX: net.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6475) · [ares_dns_record.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-665) · [Адаптер LMX: net.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6475)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

Замените type вопроса другим type. Это можно использовать, когда необходимо запросить более одного class адресов (например, A и AAAA).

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_query_set_type`](../net.lm2#L6470):**

```lm2
net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
```

<a id="worked-capi_e1adc67dd016803f"></a>
**Пример на LMX · `ares_dns_record_query_set_type`**

Вызовем `ares_dns_record_query_set_type` один раз и сравним код с ожидаемым для этого случая.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_type(dnsrec idx qtype)
int: matched := observed = expectedStatus
```

Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

**Реализация C:** [ares_dns_record.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-306)

Источник: [ares_dns_record.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-669) · [Адаптер LMX: net.lm2:6458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6458) · [ares_dns_record.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-677) · [Адаптер LMX: net.lm2:6458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6458)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

Добавьте record ресурса в record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr_out` | `@@ares_dns_rr_t` | [out] pointer на созданную record ресурса.  Этот pointer принадлежит самой record DNS, он доступен только для облегчения добавления field, специфичных для RR. |
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для добавления record ресурса. |
| `name` | `const: @char` | [in] Имя record ресурса/имя хоста |
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `rclass` | `ares_dns_class_t` | [in] class |
| `ttl` | `uint` | [in] TTL |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_record_rr_add`](../net.lm2#L7038):**

```lm2
net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
```

**Реализация C:** [ares_dns_record.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-396)

Источник: [ares_dns_record.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-712) · [Адаптер LMX: net.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7018) · [ares_dns_record.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-725) · [Адаптер LMX: net.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7018)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

Получите количество record ресурсов в соответствующем разделе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел.  ARES_SECTION_ANSWER используется чаще всего. |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

**Результат:** количество record ресурсов.

**Форма вызова [`ares_dns_record_rr_cnt`](../net.lm2#L6727):**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
```

**Реализация C:** [ares_dns_record.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-349)

Источник: [ares_dns_record.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-702) · [Адаптер LMX: net.lm2:6718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6718) · [ares_dns_record.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-708) · [Адаптер LMX: net.lm2:6718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6718)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

Удалить record ресурса на основе раздела и index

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

**Результат:** ARES_SUCCESS в случае успеха, в противном случае — error code.

**Форма вызова [`ares_dns_record_rr_del`](../net.lm2#L6419):**

```lm2
net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
```

**Реализация C:** [ares_dns_record.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-450)

Источник: [ares_dns_record.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-753) · [Адаптер LMX: net.lm2:6408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6408) · [ares_dns_record.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-760) · [Адаптер LMX: net.lm2:6408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6408)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

Получите доступную для record record ресурса на основе раздела и index.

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

**Результат:** NULL при неправильном использовании, в противном случае — записываемый pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get`](../net.lm2#L6434):**

```lm2
net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
```

**Реализация C:** [ares_dns_record.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-474)

Источник: [ares_dns_record.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-730) · [Адаптер LMX: net.lm2:6423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6423) · [ares_dns_record.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-737) · [Адаптер LMX: net.lm2:6423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6423)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

Получите недоступную для record record ресурса на основе раздела и index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Инициализированный object record |
| `sect` | `ares_dns_section_t` | [in] Раздел для record ресурса |
| `idx` | `size_t` | [in] index record ресурса в разделе |

**Тип результата LMX:** `const: @ares_dns_rr_t`.

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

**Результат:** NULL при неправильном использовании, в противном случае константный pointer на record ресурса.

**Форма вызова [`ares_dns_record_rr_get_const`](../net.lm2#L6743):**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
```

**Реализация C:** [ares_dns_record.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-499)

Источник: [ares_dns_record.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-741) · [Адаптер LMX: net.lm2:6732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6732) · [ares_dns_record.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-749) · [Адаптер LMX: net.lm2:6732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6732)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

Перезаписать идентификатор запроса DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Инициализированный object record |
| `id` | `ushort` | [in] DNS Идентификатор запроса |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

**Результат:** ARES_TRUE в случае успеха, ARES_FALSE в случае ошибки использования.

**Форма вызова [`ares_dns_record_set_id`](../net.lm2#L6500):**

```lm2
net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
```

<a id="worked-capi_94a9d522015c7d62"></a>
**Пример на LMX · `ares_dns_record_set_id`**

Соберём входные данные для `ares_dns_record_set_id` в одном описании метода.

```lm2
ReadAresDnsRecordSetId:
    @net\dns\cares\ares_dns_record_t: dnsrec
    ushort: id
    return: net\dns\cares\ares_bool_t
    run:
        return: net\dns\cares\ares_dns_record_set_id(dnsrec id)
```

При вызове `run` получим значение типа `ares_bool_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [ares_dns_record.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-100)

Источник: [ares_dns_record.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-607) · [Адаптер LMX: net.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6491) · [ares_dns_record.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-613) · [Адаптер LMX: net.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6491)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

Добавьте данные значения двоичного array (ABINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение будет добавлено как последний элемент array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const: @uchar` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_add_abin`](../net.lm2#L6536):**

```lm2
net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
```

**Реализация C:** [ares_dns_record.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-925)

Источник: [ares_dns_record.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-879) · [Адаптер LMX: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6522) · [ares_dns_record.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-889) · [Адаптер LMX: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6522)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

Удалить данные значения двоичного array (ABINP) для указанной record ресурса и ключа по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Значение в index будет удалено.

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_del_abin`](../net.lm2#L6598):**

```lm2
net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
```

**Реализация C:** [ares_dns_record.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-908)

Источник: [ares_dns_record.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-894) · [Адаптер LMX: net.lm2:6586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6586) · [ares_dns_record.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-903) · [Адаптер LMX: net.lm2:6586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6586)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

Удалите опцию для RR по идентификатору.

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

**Результат:** ARES_SUCCESS, если удален, ARES_ENOTFOUND, если не найден.

**Форма вызова [`ares_dns_rr_del_opt_byid`](../net.lm2#L6648):**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
```

**Реализация C:** [ares_dns_record.c:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1459)

Источник: [ares_dns_record.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-922) · [Адаптер LMX: net.lm2:6637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6637) · [ares_dns_record.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-929) · [Адаптер LMX: net.lm2:6637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6637)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

Получите pointer на данные двоичного array по указанному index. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP. Если ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину. Если вы хотите объединить все элементы array, вместо этого можно использовать ares_dns_rr_get_bin().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index значения для получения |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

**Тип результата LMX:** `const: @uchar`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_abin`](../net.lm2#L6942):**

```lm2
net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
```

**Реализация C:** [ares_dns_record.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-890)

Источник: [ares_dns_record.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1017) · [Адаптер LMX: net.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6927) · [ares_dns_record.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1030) · [Адаптер LMX: net.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6927)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

Получите счетчик array сохраненных двоичных значений. Может использоваться только с ключами с datatype ARES_DATATYPE_ABINP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** количество значений

**Форма вызова [`ares_dns_rr_get_abin_cnt`](../net.lm2#L6836):**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-873)

Источник: [ares_dns_record.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1007) · [Адаптер LMX: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6826) · [ares_dns_record.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1014) · [Адаптер LMX: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

Получите pointer на адрес ipv4. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `const: @struct_in_addr`.

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** pointer на адрес ipv4 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr`](../net.lm2#L6822):**

```lm2
net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-748)

Источник: [ares_dns_record.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-933) · [Адаптер LMX: net.lm2:6813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6813) · [ares_dns_record.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-941) · [Адаптер LMX: net.lm2:6813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6813)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

Получите pointer на адрес ipv6. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `const: @struct_ares_in6_addr`.

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** pointer на адрес ipv6 или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_addr6`](../net.lm2#L6809):**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-765)

Источник: [ares_dns_record.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-943) · [Адаптер LMX: net.lm2:6800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6800) · [ares_dns_record.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-951) · [Адаптер LMX: net.lm2:6800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6800)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

Получите pointer на двоичные данные. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP,  или ARES_DATATYPE_ABINP. Если BINP или ABINP, данные гарантированно будут иметь терминатор NULL, который не включен в длину.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `len` | `@size_t` | [out] Длина возвращаемых двоичных данных |

**Тип результата LMX:** `const: @uchar`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

**Результат:** двоичные данные pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_bin`](../net.lm2#L6901):**

```lm2
net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
```

**Реализация C:** [ares_dns_record.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-833)

Источник: [ares_dns_record.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-993) · [Адаптер LMX: net.lm2:6888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6888) · [ares_dns_record.h:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1004) · [Адаптер LMX: net.lm2:6888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6888)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

Получить class record ресурса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `ares_dns_class_t`.

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

**Результат:** class

**Форма вызова [`ares_dns_rr_get_class`](../net.lm2#L7236):**

```lm2
net\dns\cares\ares_dns_rr_get_class(input_rr)
```

**Реализация C:** [ares_dns_record.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-521)

Источник: [ares_dns_record.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-779) · [Адаптер LMX: net.lm2:7229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7229) · [ares_dns_record.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-784) · [Адаптер LMX: net.lm2:7229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7229)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

Получите список ключей record ресурсов, которые можно установить или получить для type record ресурса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] type record |
| `cnt` | `@size_t` | [out] Количество возвращенных ключей |

**Тип результата LMX:** `const: @ares_dns_rr_key_t`.

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

**Результат:** array ключей, связанных с record ресурса

**Форма вызова [`ares_dns_rr_get_keys`](../net.lm2#L5885):**

```lm2
net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
```

**Реализация C:** [ares_dns_mapping.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-603)

Источник: [ares_dns_record.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:5876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5876) · [ares_dns_record.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:5876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5876)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

Получить имя/имя хоста record ресурса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

**Результат:** Имя

**Форма вызова [`ares_dns_rr_get_name`](../net.lm2#L7258):**

```lm2
net\dns\cares\ares_dns_rr_get_name(input_rr)
```

**Реализация C:** [ares_dns_record.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-505)

Источник: [ares_dns_record.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-765) · [Адаптер LMX: net.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7251) · [ares_dns_record.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-770) · [Адаптер LMX: net.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7251)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

Получите опцию RR по index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `idx` | `size_t` | [in] index record опциона |
| `val` | `const: @@uchar` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений.  Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

**Результат:** Ключ/идентификатор опции в случае успеха, 65535 в случае неправильного использования.

**Форма вызова [`ares_dns_rr_get_opt`](../net.lm2#L6922):**

```lm2
net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
```

**Реализация C:** [ares_dns_record.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1018)

Источник: [ares_dns_record.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1043) · [Адаптер LMX: net.lm2:6906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6906) · [ares_dns_record.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1057) · [Адаптер LMX: net.lm2:6906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6906)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

Получите опцию для RR по ключу/идентификатору опции.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `ushort` | [in] Идентификатор ключа record опции (это не index). |
| `val` | `const: @@uchar` | [out] Опционально. pointer, передаваемый по ссылке для хранения значения. Опции могут не иметь значений. Возвращаемое значение гарантированно будет завершено NULL, однако в большинстве случаев его невозможно распечатать. |
| `val_len` | `@size_t` | [out] Опционально. pointer, передаваемый по ссылке, для хранения длины значения. |

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

**Результат:** ARES_TRUE при успехе, ARES_FALSE при неправильном использовании.

**Форма вызова [`ares_dns_rr_get_opt_byid`](../net.lm2#L6963):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
```

**Реализация C:** [ares_dns_record.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1056)

Источник: [ares_dns_record.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1060) · [Адаптер LMX: net.lm2:6947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6947) · [ares_dns_record.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1073) · [Адаптер LMX: net.lm2:6947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6947)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

Получите количество опций, сохраненных для RR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** count или 0, если нет.

**Форма вызова [`ares_dns_rr_get_opt_cnt`](../net.lm2#L6844):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1001)

Источник: [ares_dns_record.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1034) · [Адаптер LMX: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6826) · [ares_dns_record.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1040) · [Адаптер LMX: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6826)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

Получить pointer на string. Может использоваться только с ключами с datatype ARES_DATATYPE_STR и ARES_DATATYPE_NAME.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** string pointer или NULL в случае ошибки

**Форма вызова [`ares_dns_rr_get_str`](../net.lm2#L6796):**

```lm2
net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-983)

Источник: [ares_dns_record.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-953) · [Адаптер LMX: net.lm2:6786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6786) · [ares_dns_record.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-960) · [Адаптер LMX: net.lm2:6786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6786)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

Получите record ресурса TTL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

**Результат:** TTL

**Форма вызова [`ares_dns_rr_get_ttl`](../net.lm2#L7269):**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(input_rr)
```

<a id="worked-capi_4226932c0c050588"></a>
**Пример на LMX · `ares_dns_rr_get_ttl`**

Сверим ответ `ares_dns_rr_get_ttl` с контрольным значением `expected` того же типа.

```lm2
uint: observed := net\dns\cares\ares_dns_rr_get_ttl(rr)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [ares_dns_record.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-529)

Источник: [ares_dns_record.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-786) · [Адаптер LMX: net.lm2:7262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7262) · [ares_dns_record.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-791) · [Адаптер LMX: net.lm2:7262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7262)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

Получить type record ресурса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |

**Тип результата LMX:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

**Результат:** type

**Форма вызова [`ares_dns_rr_get_type`](../net.lm2#L7247):**

```lm2
net\dns\cares\ares_dns_rr_get_type(input_rr)
```

**Реализация C:** [ares_dns_record.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-513)

Источник: [ares_dns_record.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-772) · [Адаптер LMX: net.lm2:7240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7240) · [ares_dns_record.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-777) · [Адаптер LMX: net.lm2:7240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7240)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

Получите 16-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** 16-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u16`](../net.lm2#L6883):**

```lm2
net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-799)

Источник: [ares_dns_record.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-973) · [Адаптер LMX: net.lm2:6874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6874) · [ares_dns_record.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-980) · [Адаптер LMX: net.lm2:6874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6874)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

Получить 32-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** 32-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u32`](../net.lm2#L6870):**

```lm2
net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-816)

Источник: [ares_dns_record.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-983) · [Адаптер LMX: net.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6861) · [ares_dns_record.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-990) · [Адаптер LMX: net.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6861)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

Получить 8-битное integer без знака. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |

**Тип результата LMX:** `uchar`.

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Результат:** 8-битное integer без знака

**Форма вызова [`ares_dns_rr_get_u8`](../net.lm2#L6857):**

```lm2
net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
```

**Реализация C:** [ares_dns_record.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-782)

Источник: [ares_dns_record.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-963) · [Адаптер LMX: net.lm2:6848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6848) · [ares_dns_record.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-970) · [Адаптер LMX: net.lm2:6848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6848)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

Получите datatype, связанный с ключом record ресурса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

**Тип результата LMX:** `ares_dns_datatype_t`.

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

**Результат:** datatype

**Форма вызова [`ares_dns_rr_key_datatype`](../net.lm2#L5638):**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(input_key)
```

**Реализация C:** [ares_dns_mapping.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-466)

Источник: [ares_dns_record.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:5631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5631) · [ares_dns_record.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:5631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5631)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

Получите type record ресурса DNS, связанный с ключом record ресурса.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Ключ record ресурса |

**Тип результата LMX:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

**Результат:** DNS type record ресурса

**Форма вызова [`ares_dns_rr_key_to_rec_type`](../net.lm2#L5649):**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
```

**Реализация C:** [ares_dns_mapping.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-191)

Источник: [ares_dns_record.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:5642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5642) · [ares_dns_record.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-554) · [Адаптер LMX: net.lm2:5642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5642)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

Строковое представление parameter record ресурса DNS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] DNS Ресурсный parameter record |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

**Результат:** string

**Форма вызова [`ares_dns_rr_key_tostr`](../net.lm2#L5660):**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(input_key)
```

**Реализация C:** [ares_dns_mapping.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-285)

Источник: [ares_dns_record.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-447) · [Адаптер LMX: net.lm2:5653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5653) · [ares_dns_record.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-452) · [Адаптер LMX: net.lm2:5653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5653)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

Установите datatype адреса ipv4 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `const: @struct_in_addr` | [in] pointer на адрес ipv4, который нужно использовать. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr`](../net.lm2#L6581):**

```lm2
net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
```

**Реализация C:** [ares_dns_record.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1105)

Источник: [ares_dns_record.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-793) · [Адаптер LMX: net.lm2:6569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6569) · [ares_dns_record.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-801) · [Адаптер LMX: net.lm2:6569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6569)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

Установите datatype адреса ipv6 для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_INADDR6.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `addr` | `const: @struct_ares_in6_addr` | [in] pointer на IPv6-адрес, который нужно использовать. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_addr6`](../net.lm2#L6564):**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
```

**Реализация C:** [ares_dns_record.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1123)

Источник: [ares_dns_record.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-805) · [Адаптер LMX: net.lm2:6552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6552) · [ares_dns_record.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-814) · [Адаптер LMX: net.lm2:6552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6552)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

Установите двоичные данные (BIN или BINP) для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_BIN или ARES_DATATYPE_BINP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const: @uchar` | [in] pointer на двоичные данные. |
| `len` | `size_t` | [in] Длина двоичных данных |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_bin`](../net.lm2#L6547):**

```lm2
net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
```

**Реализация C:** [ares_dns_record.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1242)

Источник: [ares_dns_record.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-865) · [Адаптер LMX: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6522) · [ares_dns_record.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-874) · [Адаптер LMX: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6522)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

Установите опцию для RR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `opt` | `ushort` | [in] Идентификатор ключа record опции. |
| `val` | `const: @uchar` | [out] Опционально. Значение, которое можно связать с опцией. |
| `val_len` | `size_t` | [out] Длина переданного значения. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_opt`](../net.lm2#L6684):**

```lm2
net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
```

**Реализация C:** [ares_dns_record.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1424)

Источник: [ares_dns_record.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-907) · [Адаптер LMX: net.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6669) · [ares_dns_record.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-916) · [Адаптер LMX: net.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6669)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

Установите строковые данные для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_STR или ARES_DATATYPE_NAME.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] pointer на record ресурса |
| `key` | `ares_dns_rr_key_t` | [in] DNS Ключ record ресурса |
| `val` | `const: @char` | [in] pointer на string, которую необходимо установить. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_str`](../net.lm2#L6517):**

```lm2
net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
```

**Реализация C:** [ares_dns_record.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1314)

Источник: [ares_dns_record.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-817) · [Адаптер LMX: net.lm2:6505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6505) · [ares_dns_record.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-825) · [Адаптер LMX: net.lm2:6505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6505)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

Установите 16-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U16.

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u16`](../net.lm2#L6664):**

```lm2
net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
```

**Реализация C:** [ares_dns_record.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1160)

Источник: [ares_dns_record.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-841) · [Адаптер LMX: net.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6652) · [ares_dns_record.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-849) · [Адаптер LMX: net.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6652)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

Установите 32-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U32.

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u32`](../net.lm2#L6632):**

```lm2
net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
```

**Реализация C:** [ares_dns_record.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1178)

Источник: [ares_dns_record.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-853) · [Адаптер LMX: net.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6620) · [ares_dns_record.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-861) · [Адаптер LMX: net.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6620)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

Установите 8-битное integer без знака для указанной record ресурса и ключа. Может использоваться только с ключами с datatype ARES_DATATYPE_U8.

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

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_rr_set_u8`](../net.lm2#L6615):**

```lm2
net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
```

**Реализация C:** [ares_dns_record.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=ru#line-1142)

Источник: [ares_dns_record.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-829) · [Адаптер LMX: net.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6603) · [ares_dns_record.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-837) · [Адаптер LMX: net.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6603)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

Строковое представление раздела record ресурса DNS

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `section` | `ares_dns_section_t` | Раздел [in] |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

**Результат:** string

**Форма вызова [`ares_dns_section_tostr`](../net.lm2#L5692):**

```lm2
net\dns\cares\ares_dns_section_tostr(input_section)
```

**Реализация C:** [ares_dns_mapping.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=ru#line-752)

Источник: [ares_dns_record.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-454) · [Адаптер LMX: net.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5685) · [ares_dns_record.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-459) · [Адаптер LMX: net.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5685)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

Напишите полное сообщение DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |
| `buf` | `@@uchar` | [out] pointer, передаваемый по ссылке, который необходимо заполнить сообщением DNS.  Вызывающий объект должен вызвать ares_free_string(). |
| `buf_len` | `@size_t` | [out] Длина возвращенного buffer, содержащего сообщение DNS. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

**Результат:** ARES_SUCCESS об успехе

**Форма вызова [`ares_dns_write`](../net.lm2#L6760):**

```lm2
net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
```

**Реализация C:** [ares_dns_write.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=ru#line-1201)

Источник: [ares_dns_record.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1092) · [Адаптер LMX: net.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6748) · [ares_dns_record.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=ru#line-1100) · [Адаптер LMX: net.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6748)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

ares_dup() дублирует handle канала со всеми его параметрами и возвращает новый handle канала.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `src` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_dup`](../net.lm2#L6976):**

```lm2
net\dns\cares\ares_dup(input_dest input_src)
```

**Реализация C:** [ares_init.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-473)

Источник: [ares_init.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-471) · [ares.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:6968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6968)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `const: @uchar` | Начало имени или строки в кодировании DNS внутри исходного пакета. † |
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `s` | `@@char` | Принимает выделенную декодированную строку или DNS-имя. † |
| `enclen` | `@long` | Принимает число байтов исходного пакета, занятых закодированным именем или строкой. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_expand_name`](../net.lm2#L5950):**

```lm2
net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
```

**Реализация C:** [ares_expand_name.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=ru#line-84)

Источник: [ares.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-973) · [Адаптер LMX: net.lm2:5936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5936)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoded` | `const: @uchar` | Начало имени или строки в кодировании DNS внутри исходного пакета. † |
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `s` | `@@uchar` | Принимает выделенную декодированную строку или DNS-имя. † |
| `enclen` | `@long` | Принимает число байтов исходного пакета, занятых закодированным именем или строкой. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_expand_string`](../net.lm2#L5969):**

```lm2
net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
```

**Реализация C:** [ares_expand_string.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=ru#line-93)

Источник: [ares.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-977) · [Адаптер LMX: net.lm2:5955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5955)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `read_fds` | `@fd_set` | Принимает сокеты резолвера для наблюдения за выбранной готовностью чтения или записи. † |
| `write_fds` | `@fd_set` | Принимает сокеты резолвера для наблюдения за выбранной готовностью чтения или записи. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_fds`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_fds.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=ru#line-30)

Источник: [ares.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-906) · [Описание LMX: network_extra_cares.lmx:188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-188)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

* ares_free_data() — внешняя function API. * * Эта function должна использоваться приложением для освобождения memory данных, * которая была выделена внутри некоторой function c-ares и для которой pointer * уже был возвращен вызывающему приложению. Список * function c-ares, возвращающих pointer, которые необходимо освободить с помощью этой * function: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dataptr` | `@` | Освобождаемые данные результата c-ares. † |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_free_data`](../net.lm2#L7082):**

```lm2
net\dns\cares\ares_free_data(input_dataptr)
```

**Реализация C:** [ares_data.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=ru#line-46)

Источник: [ares_data.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=ru#line-32) · [ares.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1149) · [Адаптер LMX: net.lm2:7074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7074)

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

**Форма вызова [`ares_free_hostent`](../net.lm2#L7319):**

```lm2
net\dns\cares\ares_free_hostent(input_host)
```

**Реализация C:** [ares_free_hostent.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=ru#line-33)

Источник: [ares.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1147) · [Адаптер LMX: net.lm2:7315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7315)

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

**Форма вызова [`ares_free_string`](../net.lm2#L7090):**

```lm2
net\dns\cares\ares_free_string(input_str)
```

**Реализация C:** [ares_free_string.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=ru#line-30)

Источник: [ares.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1145) · [Адаптер LMX: net.lm2:7086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7086)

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

**Форма вызова [`ares_freeaddrinfo`](../net.lm2#L7300):**

```lm2
net\dns\cares\ares_freeaddrinfo(input_ai)
```

**Реализация C:** [ares_freeaddrinfo.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=ru#line-57)

Источник: [ares.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-556) · [Адаптер LMX: net.lm2:7296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7296)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@@struct_ares_addr_node` | Принимает список настроенных DNS-серверов, включая порты, если они запрошены. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1153)

Источник: [ares.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1191) · [Описание LMX: network_extra_cares.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-193)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

**Тип результата LMX:** `@char`.

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Нативный результат:** `char *`.

**Форма вызова [`ares_get_servers_csv`](../net.lm2#L7149):**

```lm2
net\dns\cares\ares_get_servers_csv(input_channel)
```

**Реализация C:** [ares_update_servers.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1358)

Источник: [ares.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1189) · [Адаптер LMX: net.lm2:7144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7144)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `@@struct_ares_addr_port_node` | Принимает список настроенных DNS-серверов, включая порты, если они запрошены. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Форма вызова `ares_get_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1208)

Источник: [ares.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1196) · [Описание LMX: network_extra_cares.lmx:195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `node` | `const: @char` | Имя узла или текстовый адрес для разрешения. † |
| `service` | `const: @char` | Имя сервиса или текстовый номер порта для разрешаемого адреса. † |
| `hints` | `const: @struct_ares_addrinfo_hints` | Ограничения разрешения адресов: семейство адресов, тип сокета и протокол. † |
| `callback` | `ares_addrinfo_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_getaddrinfo`](../net.lm2#L6197):**

```lm2
net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
```

**Реализация C:** [ares_getaddrinfo.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=ru#line-756)

Источник: [ares.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-551) · [Адаптер LMX: net.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6181)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `addr` | `const: @` | Двоичный IP-адрес, для которого запрашиваются обратные DNS-сведения об узле. † |
| `addrlen` | `int` | Длина или размер данных, на которые ссылается `addr`. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `callback` | `ares_host_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_gethostbyaddr`](../net.lm2#L6245):**

```lm2
net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
```

**Реализация C:** [ares_gethostbyaddr.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=ru#line-108)

Источник: [ares.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-895) · [Адаптер LMX: net.lm2:6230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6230)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const: @char` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `callback` | `ares_host_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Форма вызова `ares_gethostbyname`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_gethostbyname.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-99)

Источник: [ares.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-887) · [Описание LMX: network_extra_cares.lmx:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-198)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const: @char` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `host` | `@@struct_hostent` | Принимает сведения об узле и адресах из локального файла hosts. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_gethostbyname_file`](../net.lm2#L6213):**

```lm2
net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
```

**Реализация C:** [ares_gethostbyname.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=ru#line-329)

Источник: [ares.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-891) · [Адаптер LMX: net.lm2:6202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6202)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `sa` | `const: @struct_sockaddr` | Адрес сокета, для которого запрашиваются имена узла и сервиса. † |
| `salen` | `ares_socklen_t` | Длина или размер данных, на которые ссылается `sa`. † |
| `flags` | `int` | Флаги получения имён, управляющие числовыми формами и обязательным разрешением узла или сервиса. † |
| `callback` | `ares_nameinfo_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_getnameinfo`](../net.lm2#L6362):**

```lm2
net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
```

**Реализация C:** [ares_getnameinfo.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=ru#line-188)

Источник: [ares.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-899) · [Адаптер LMX: net.lm2:6347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6347)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `socks` | `@ares_socket_t` | Массив для сокетов резолвера, участвующих в ожидающих запросах. † |
| `numsocks` | `int` | Количество элементов `socks`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Форма вызова `ares_getsock`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_getsock.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=ru#line-29)

Источник: [ares.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-911) · [Описание LMX: network_extra_cares.lmx:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-201)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

char * inet_ntop(af, src, dst, size) преобразует адрес сетевого format в format представления.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `src` | `const: @` | Двоичный сетевой адрес для текстового форматирования. † |
| `dst` | `@char` | Целевой буфер для текстового сетевого адреса. † |
| `size` | `ares_socklen_t` | Вместимость целевого буфера текстового адреса в байтах. † |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

**Результат:** pointer на адрес format представления («dst») или NULL (см. номер ошибки).
автор:
Пол Викси, 1996.

**Форма вызова [`ares_inet_ntop`](../net.lm2#L6041):**

```lm2
net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
```

<a id="worked-capi_2a1d5121729b5dcd"></a>
**Пример на LMX · `ares_inet_ntop`**

Сохраним адрес, возвращённый `ares_inet_ntop`, и проверим его перед обращением к данным.

```lm2
const: @char: address := net\dns\cares\ares_inet_ntop(af src dst size)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [inet_ntop.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=ru#line-64)

Источник: [inet_ntop.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=ru#line-56) · [ares.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1199) · [Адаптер LMX: net.lm2:6028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6028)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

int inet_pton(af, src, dst) преобразует адрес (не сеть) из представления в сетевой format, например POSIX inet_pton(). Длина префикса "/bits" обозначает префикс, а не адрес (RFC 4291 раздел 2.3 по сравнению с текстовыми формами адреса из раздела 2.2), и отклоняется; В случае успеха dst всегда записывается полностью (4 byte для AF_INET, 16 byte для AF_INET6). Для сети с длиной префикса используйте ares_inet_net_pton().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `src` | `const: @char` | Текстовый адрес IPv4/IPv6 для разбора. † |
| `dst` | `@` | Место записи разобранного двоичного IP-адреса. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

**Результат:** 1 в случае успеха, 0, если src не является допустимым адресом для af (как это делает POSIX
inet_pton()  для любого неразбираемого ввода), или -1 с errno, установленным в EAFNOSUPPORT, если af не поддерживается.

**Форма вызова [`ares_inet_pton`](../net.lm2#L6023):**

```lm2
net\dns\cares\ares_inet_pton(input_af input_src input_dst)
```

**Реализация C:** [inet_net_pton.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=ru#line-443)

Источник: [inet_net_pton.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=ru#line-429) · [ares.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1202) · [Адаптер LMX: net.lm2:6009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6009)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

Из бионических источников

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Форма вызова `ares_init`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_init.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-67)

Источник: [ares_init.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-51) · [ares.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-495) · [Описание LMX: network_extra_cares.lmx:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-205)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `options` | `const: @struct_ares_options` | Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики. † |
| `optmask` | `int` | Маска полей переданных настроек резолвера, содержащих действующие значения. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_init_options`](../net.lm2#L6991):**

```lm2
net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
```

**Реализация C:** [ares_init.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-256)

Источник: [ares.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-498) · [Адаптер LMX: net.lm2:6981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6981)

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

**Форма вызова [`ares_library_android_initialized`](../net.lm2#L7057):**

```lm2
net\dns\cares\ares_library_android_initialized()
```

**Реализация C:** [ares_android.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-234)

Источник: [ares.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-483) · [Адаптер LMX: net.lm2:7052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7052)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d80d92fb038d9e2e"></a>
## `ares_library_cleanup`

### Аргументы

Без аргументов.

```c
CARES_EXTERN void ares_library_cleanup ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_library_cleanup`](../net.lm2#L7069):**

```lm2
net\dns\cares\ares_library_cleanup()
```

**Реализация C:** [ares_library_init.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-158)

Источник: [ares.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-491) · [Адаптер LMX: net.lm2:7065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7065)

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

**Форма вызова [`ares_library_init`](../net.lm2#L5851):**

```lm2
net\dns\cares\ares_library_init(input_flags)
```

<a id="worked-capi_3a55036aae11e3df"></a>
**Пример на LMX · `ares_library_init`**

Сверим ответ `ares_library_init` с контрольным значением `expected` того же типа.

```lm2
int: observed := net\dns\cares\ares_library_init(flags)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [ares_library_init.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-128)

Источник: [ares.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-473) · [Адаптер LMX: net.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5846)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)

<a id="scenario-more_systems_cares_dns_packet"></a>
**Собрать и разобрать DNS-вопрос без сети**

Создадим DNS-вопрос типа A для sensor.local с идентификатором 0x1234. Тип A запрашивает IPv4-адрес; запись в буфер не отправляет пакет.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/network_extra_cares.lm2"

MoreSystemsCaresDnsPacket:
    return: int
    run:
        Standard\assert(net\dns\cares\ares_library_init(CaresNative\ARES_LIB_INIT_ALL()) = CaresNative\ARES_SUCCESS())
        @net\dns\cares\ares_dns_record_t: query := 0
        @net\dns\cares\ares_dns_record_t: parsed := 0
        Standard\assert(net\dns\cares\ares_dns_record_create(@query 0x1234 CaresNative\ARES_FLAG_RD() CaresNative\ARES_OPCODE_QUERY() CaresNative\ARES_RCODE_NOERROR()) = CaresNative\ARES_SUCCESS())
        Standard\assert(net\dns\cares\ares_dns_record_query_add(query "sensor.local" CaresNative\ARES_REC_TYPE_A() CaresNative\ARES_CLASS_IN()) = CaresNative\ARES_SUCCESS())
        @uchar: wire := 0
        size_t: size := 0
        Standard\assert(net\dns\cares\ares_dns_write(query @wire @size) = CaresNative\ARES_SUCCESS() && size > 12)
        Standard\assert(net\dns\cares\ares_dns_parse(wire size 0 @parsed) = CaresNative\ARES_SUCCESS())
        Standard\assert(net\dns\cares\ares_dns_record_get_id(parsed) = 0x1234 && net\dns\cares\ares_dns_record_query_cnt(parsed) = 1)
        @char: name := 0
        net\dns\cares\ares_dns_rec_type_t: type
        net\dns\cares\ares_dns_class_t: category
        Standard\assert(net\dns\cares\ares_dns_record_query_get(parsed 0 @name @type @category) = CaresNative\ARES_SUCCESS())
        Standard\assert(Standard\strcmp(name "sensor.local") = 0 && type = CaresNative\ARES_REC_TYPE_A() && category = CaresNative\ARES_CLASS_IN())
        net\dns\cares\ares_dns_record_destroy(parsed)
        net\dns\cares\ares_free_string(wire)
        net\dns\cares\ares_dns_record_destroy(query)
        net\dns\cares\ares_library_cleanup()
        Standard\puts("DNS: sensor.local A IN, ID = 0x1234")
        return: 0
```

После разбора сохраняются идентификатор, имя, тип и класс IN. Оба объекта сообщения и выделенный буфер освобождаются отдельно.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`ares_library_init_android`](../net.lm2#L5871):**

```lm2
net\dns\cares\ares_library_init_android(input_connectivity_manager)
```

**Реализация C:** [ares_android.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-107)

Источник: [ares.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-482) · [Адаптер LMX: net.lm2:5866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5866)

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

**Форма вызова [`ares_library_init_jvm`](../net.lm2#L7099):**

```lm2
net\dns\cares\ares_library_init_jvm(input_jvm)
```

**Реализация C:** [ares_android.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=ru#line-102)

Источник: [ares.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-481) · [Адаптер LMX: net.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7095)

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

**Форма вызова [`ares_library_init_mem`](../net.lm2#L6004):**

```lm2
net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
```

**Реализация C:** [ares_library_init.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-142)

Источник: [ares.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-475) · [Адаптер LMX: net.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5993)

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

**Форма вызова [`ares_library_initialized`](../net.lm2#L7062):**

```lm2
net\dns\cares\ares_library_initialized()
```

**Реализация C:** [ares_library_init.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=ru#line-179)

Источник: [ares.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-489) · [Адаптер LMX: net.lm2:7052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7052)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | DNS-имя, записи или адреса узла которого запрашиваются. † |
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

Источник: [ares.h:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-969) · [Описание LMX: network_extra_cares.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-214)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

* Анализируем buffer, начиная с *abuf и длиной alen byte, * ранее полученный в результате вызова ares_search. Поместите результаты в *host, если оно не равно нулю. * Кроме того, если значение addrttls не равно null, поместите в этот array до *naddrttls IPv4-address вместе с * их TTL и задайте для *naddrttls количество address, * записанных таким образом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |
| `addrttls` | `@struct_ares_addrttl` | Массив для разрешённых IP-адресов вместе со значениями времени жизни DNS. † |
| `naddrttls` | `@int` | Количество элементов `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_a_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_a_reply.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=ru#line-48)

Источник: [ares.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1098) · [Описание LMX: network_extra_cares.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-216) · [ares.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1106) · [Описание LMX: network_extra_cares.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-216)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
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

Источник: [ares.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1110) · [Описание LMX: network_extra_cares.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-217)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `caa_out` | `@@struct_ares_caa_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_caa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_caa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=ru#line-30)

Источник: [ares.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1114) · [Описание LMX: network_extra_cares.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-218)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `mx_out` | `@@struct_ares_mx_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_mx_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_mx_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=ru#line-30)

Источник: [ares.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1127) · [Описание LMX: network_extra_cares.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-219)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `naptr_out` | `@@struct_ares_naptr_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_naptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_naptr_reply.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=ru#line-29)

Источник: [ares.h:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1136) · [Описание LMX: network_extra_cares.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-220)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ns_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_ns_reply.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=ru#line-39)

Источник: [ares.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1121) · [Описание LMX: network_extra_cares.lmx:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-221)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `addr` | `const: @` | Двоичный IP-адрес, для которого запрашиваются обратные DNS-сведения об узле. † |
| `addrlen` | `int` | Длина или размер данных, на которые ссылается `addr`. † |
| `family` | `int` | Семейство адресов, выбирающее трактовку IPv4 или IPv6. † |
| `host` | `@@struct_hostent` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_ptr_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_ptr_reply.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=ru#line-186)

Источник: [ares.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1117) · [Описание LMX: network_extra_cares.lmx:222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-222)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `soa_out` | `@@struct_ares_soa_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_soa_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_soa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=ru#line-30)

Источник: [ares.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1139) · [Описание LMX: network_extra_cares.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-223)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `srv_out` | `@@struct_ares_srv_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_srv_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_srv_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=ru#line-30)

Источник: [ares.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1124) · [Описание LMX: network_extra_cares.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-224)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `txt_out` | `@@struct_ares_txt_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_txt_reply.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-126)

Источник: [ares.h:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1130) · [Описание LMX: network_extra_cares.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-225)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `txt_out` | `@@struct_ares_txt_ext` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_txt_reply_ext`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_txt_reply.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=ru#line-136)

Источник: [ares.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1133) · [Описание LMX: network_extra_cares.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-226)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abuf` | `const: @uchar` | Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён. † |
| `alen` | `int` | Длина закодированного пакета DNS-ответа в байтах. † |
| `uri_out` | `@@struct_ares_uri_reply` | Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Форма вызова `ares_parse_uri_reply`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_parse_uri_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=ru#line-30)

Источник: [ares.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1142) · [Описание LMX: network_extra_cares.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-227)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

На проводе произошло что-то интересное, или произошел timeout. Посмотрите, что происходит, и отреагируйте соответствующим образом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `read_fds` | `@fd_set` | Набор готовых сокетов, возвращённый циклом событий для ожидающей работы DNS. † |
| `write_fds` | `@fd_set` | Набор готовых сокетов, возвращённый циклом событий для ожидающей работы DNS. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Форма вызова `ares_process`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_process.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-409)

Источник: [ares_process.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-406) · [ares.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-918) · [Описание LMX: network_extra_cares.lmx:229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-229)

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

**Форма вызова [`ares_process_fd`](../net.lm2#L6110):**

```lm2
net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
```

**Реализация C:** [ares_process.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-342)

Источник: [ares.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-961) · [Адаптер LMX: net.lm2:6102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6102)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

Обработка событий для нескольких file descriptor на основе mask событий, связанной с каждым file descriptor. Рекомендуется вызывать ares_process_fd() несколько раз, поскольку это приведет к срабатыванию дополнительной логики, такой как обработка timeout при каждом вызове.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал Ares |
| `events` | `const: @ares_fd_events_t` | [in] array file descriptor с событиями.  Может быть NULL, если нет событий, но может быть timeout для обработки. |
| `nevents` | `size_t` | [in] Количество элементов в array событий.  Может быть 0, если нет событий, но может быть timeout для обработки. |
| `flags` | `uint` | [in] flag для изменения поведения команды процесса. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

**Результат:** ARES_ENOMEM при нехватке memory, ARES_EFORMERR при неправильном использовании, в противном случае ARES_SUCCESS

**Форма вызова [`ares_process_fds`](../net.lm2#L6323):**

```lm2
net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
```

**Реализация C:** [ares_process.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-326)

Источник: [ares.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-943) · [Адаптер LMX: net.lm2:6306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6306) · [ares.h:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-957) · [Адаптер LMX: net.lm2:6306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6306)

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

**Форма вызова [`ares_process_pending_write`](../net.lm2#L7129):**

```lm2
net\dns\cares\ares_process_pending_write(input_channel)
```

**Реализация C:** [ares_process.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=ru#line-483)

Источник: [ares.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-546) · [Адаптер LMX: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7113)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const: @char` | DNS-имя, записи или адреса узла которого запрашиваются. † |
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

Источник: [ares.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-844) · [Описание LMX: network_extra_cares.lmx:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-233)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

Выполните запрос DNS с callback, содержащим проанализированную record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `name` | `const: @char` | [in] Имя запроса |
| `dnsclass` | `ares_dns_class_t` | [in] DNS class |
| `type` | `ares_dns_rec_type_t` | [in] DNS type record |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `@ushort` | [out] Запрос ID |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_query_dnsrec`](../net.lm2#L6176):**

```lm2
net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
```

**Реализация C:** [ares_query.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=ru#line-115)

Источник: [ares.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-848) · [Адаптер LMX: net.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6156) · [ares.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-860) · [Адаптер LMX: net.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6156)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

Получите общее количество активных запросов, ожидающих ответов от серверов. Некоторые запросы c-ares могут порождать несколько запросов, например ares_getaddrinfo() при использовании AF_UNSPEC, что будет отражено в этом числе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | [in] Инициализированный канал Ares |

**Тип результата LMX:** `size_t`.

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

**Результат:** Количество активных запросов к серверам

**Форма вызова [`ares_queue_active_queries`](../net.lm2#L7161):**

```lm2
net\dns\cares\ares_queue_active_queries(input_channel)
```

**Реализация C:** [ares_send.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-356)

Источник: [ares.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1224) · [Адаптер LMX: net.lm2:7153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7153) · [ares.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1231) · [Адаптер LMX: net.lm2:7153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7153)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

Блокировать до тех пор, пока не будет получено уведомление о том, что в queue больше нет запросов или пока не истечет указанное timeout.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал Ares |
| `timeout_ms` | `int` | [in] Количество миллисекунд ожидания опустошения queue. -1 для бесконечности. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

**Результат:** ARES_ENOTIMP, если не реализована поддержка потоков, ARES_ETIMEOUT, если истекает запрошенный timeout, ARES_SUCCESS, когда queue пуста.

**Форма вызова [`ares_queue_wait_empty`](../net.lm2#L6260):**

```lm2
net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Должно быть, уже не удерживается lock канала, только публичная function.

</details>

**Реализация C:** [ares_threads.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-551)

Источник: [ares_threads.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-550) · [ares.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1211) · [Адаптер LMX: net.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6250) · [ares.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1220) · [Адаптер LMX: net.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6250)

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

**Форма вызова [`ares_reinit`](../net.lm2#L7109):**

```lm2
net\dns\cares\ares_reinit(input_channel)
```

**Реализация C:** [ares_init.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-425)

Источник: [ares.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:7104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7104)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `options` | `@struct_ares_options` | Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики. † |
| `optmask` | `@int` | Принимает маску полей настроек, заполненных резолвером. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_save_options`](../net.lm2#L6699):**

```lm2
net\dns\cares\ares_save_options(input_channel input_options input_optmask)
```

**Реализация C:** [ares_options.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=ru#line-249)

Источник: [ares.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:6689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6689)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

Найдите имя DNS по заданному class и type. Обертка вокруг ares_search_int(), в которой сначала создается record DNS для поиска.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `name` | `const: @char` | DNS-имя, записи или адреса узла которого запрашиваются. † |
| `dnsclass` | `int` | Класс DNS-вопроса, например Internet IN. † |
| `type` | `int` | Тип ресурсной записи DNS, запрошенный вопросом. † |
| `callback` | `ares_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Форма вызова `ares_search`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_search.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-431)

Источник: [ares_search.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-428) · [ares.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-867) · [Описание LMX: network_extra_cares.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-239)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

Найдите полное сообщение DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `const: @ares_dns_record_t` | [in] pointer на инициализированный и заполненный object record DNS. |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

**Результат:** Один из status code c-ares.  Во всех случаях, за исключением ARES_EFORMERR из-за неправильного использования, этот error code также будет отправлен в предоставленный callback.

**Форма вызова [`ares_search_dnsrec`](../net.lm2#L6301):**

```lm2
net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Найдите record DNS. Обертка ares_search_int().

</details>

**Реализация C:** [ares_search.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-478)

Источник: [ares_search.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=ru#line-477) · [ares.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-871) · [Адаптер LMX: net.lm2:6286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6286) · [ares.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-882) · [Адаптер LMX: net.lm2:6286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6286)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `qbuf` | `const: @uchar` | Закодированный пакет DNS-запроса для передачи. † |
| `qlen` | `int` | Длина закодированного пакета DNS-запроса в байтах. † |
| `callback` | `ares_callback` | Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния. † |
| `arg` | `@` | Контекст приложения, передаваемый соответствующему обработчику резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Форма вызова `ares_send`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_send.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-318)

Источник: [ares.h:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-824) · [Описание LMX: network_extra_cares.lmx:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-241)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

Отправьте запрос DNS как ares_dns_record_t с callback, содержащим проанализированную record DNS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] pointer на канал, по которому будут отправляться запросы. |
| `dnsrec` | `const: @ares_dns_record_t` | [in] DNS record для отправки |
| `callback` | `ares_callback_dnsrec` | [in] callback, вызываемая при завершении или сбое последовательности запроса. |
| `arg` | `@` | [in] Дополнительный argument, передаваемый в callback. |
| `qid` | `@ushort` | [out] Запрос ID |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

**Результат:** Один из status code c-ares.

**Форма вызова [`ares_send_dnsrec`](../net.lm2#L6281):**

```lm2
net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
```

**Реализация C:** [ares_send.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=ru#line-293)

Источник: [ares.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-828) · [Адаптер LMX: net.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6265) · [ares.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-839) · [Адаптер LMX: net.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6265)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

local_dev_name должен заканчиваться нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_dev_name` | `const: @char` | Имя локального сетевого устройства для привязки исходящих DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_dev`](../net.lm2#L6122):**

```lm2
net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
```

**Реализация C:** [ares_init.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-596)

Источник: [ares_init.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-595) · [ares.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-526) · [Адаптер LMX: net.lm2:6115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6115) · [ares.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-527) · [Адаптер LMX: net.lm2:6115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6115)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

Следующие 3 настраивают локальную binding для исходящего соединения socket. Используйте их для указания источника IP и/или сетевого устройства в многосетевых системах.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_ip` | `uint` | Локальный IPv4-адрес источника DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_ip4`](../net.lm2#L6375):**

```lm2
net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
```

**Реализация C:** [ares_init.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-574)

Источник: [ares.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-515) · [Адаптер LMX: net.lm2:6367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6367) · [ares.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-519) · [Адаптер LMX: net.lm2:6367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6367)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

local_ip6 должен иметь длину 16 byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `local_ip6` | `const: @uchar` | Байты локального IPv6-адреса источника DNS-запросов. † |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

**Нативный результат:** `void`.

**Форма вызова [`ares_set_local_ip6`](../net.lm2#L6225):**

```lm2
net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
```

**Реализация C:** [ares_init.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-585)

Источник: [ares_init.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-584) · [ares.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-522) · [Адаптер LMX: net.lm2:6218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6218) · [ares.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-523) · [Адаптер LMX: net.lm2:6218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6218)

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

**Форма вызова [`ares_set_pending_write_cb`](../net.lm2#L6055):**

```lm2
net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
```

**Реализация C:** [ares_socket.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-445)

Источник: [ares.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-542) · [Адаптер LMX: net.lm2:6046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6046)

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

**Форма вызова [`ares_set_server_state_callback`](../net.lm2#L6069):**

```lm2
net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
```

**Реализация C:** [ares_update_servers.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1398)

Источник: [ares.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:6060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6060)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const: @struct_ares_addr_node` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Форма вызова `ares_set_servers`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1265)

Источник: [ares.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1176) · [Описание LMX: network_extra_cares.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-249)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

format входящей string: хост[:порт][,хост[:порт]]...

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const: @char` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_set_servers_csv`](../net.lm2#L6134):**

```lm2
net\dns\cares\ares_set_servers_csv(input_channel input_servers)
```

<a id="worked-capi_715108815d0e7412"></a>
**Пример на LMX · `ares_set_servers_csv`**

Сверим ответ `ares_set_servers_csv` с контрольным значением `expected` того же типа.

```lm2
int: observed := net\dns\cares\ares_set_servers_csv(channel servers)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Мы все равно продолжим и будем чтить порты

</details>

**Реализация C:** [ares_update_servers.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1348)

Источник: [ares_update_servers.c:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1347) · [ares.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1184) · [Адаптер LMX: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6126) · [ares.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1185) · [Адаптер LMX: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6126)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const: @struct_ares_addr_port_node` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Форма вызова `ares_set_servers_ports`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_update_servers.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1289)

Источник: [ares.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1181) · [Описание LMX: network_extra_cares.lmx:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-251)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `servers` | `const: @char` | Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_set_servers_ports_csv`](../net.lm2#L6140):**

```lm2
net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
```

**Реализация C:** [ares_update_servers.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=ru#line-1353)

Источник: [ares.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1187) · [Адаптер LMX: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6126)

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

**Форма вызова [`ares_set_socket_callback`](../net.lm2#L6097):**

```lm2
net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
```

**Реализация C:** [ares_socket.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-424)

Источник: [ares.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-530) · [Адаптер LMX: net.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6088)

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

**Форма вызова [`ares_set_socket_configure_callback`](../net.lm2#L6083):**

```lm2
net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
```

**Реализация C:** [ares_socket.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=ru#line-434)

Источник: [ares.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-534) · [Адаптер LMX: net.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6074)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `funcs` | `const: @struct_ares_socket_functions` | Пользовательская таблица операций сокетов для сетевого ввода-вывода DNS. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Нативный результат:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Форма вызова `ares_set_socket_functions`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [ares_set_socket_functions.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-579)

Источник: [ares.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-579) · [Описание LMX: network_extra_cares.lmx:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=ru#line-255)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

Переопределите собственные function socket для OS с помощью предоставленного набора. Можно указать дополнительный преобразователь пользовательских данных, который будет передаваться в каждый зарегистрированный callback. Заменяет ares_set_socket_functions().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Инициализированный канал c-ares. |
| `funcs` | `const: @struct_ares_socket_functions_ex` | [in] structure, регистрирующая реализации различных function.  См. определение structure. Это будет продублировано и не обязательно должно существовать после жизни этого вызова. |
| `user_data` | `@` | [in] Пользовательские данные, которые будут передаваться при каждом вызове зарегистрированных callback. |

**Тип результата LMX:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

**Результат:** ARES_SUCCESS в случае успеха или другой error code, например ARES_EFORMERR, в случае неправильного использования.

**Форма вызова [`ares_set_socket_functions_ex`](../net.lm2#L6342):**

```lm2
net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
```

**Реализация C:** [ares_set_socket_functions.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=ru#line-89)

Источник: [ares.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-805) · [Адаптер LMX: net.lm2:6328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6328) · [ares.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-819) · [Адаптер LMX: net.lm2:6328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6328)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `@ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `sortstr` | `const: @char` | Спецификация сортировки адресов, управляющая порядком возвращаемых адресов. † |

**Тип результата LMX:** `int`.

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Нативный результат:** `int`.

**Форма вызова [`ares_set_sortlist`](../net.lm2#L6151):**

```lm2
net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
```

**Реализация C:** [ares_init.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=ru#line-609)

Источник: [ares.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-548) · [Адаптер LMX: net.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6144)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `int` | Код ошибки или состояния c-ares, описание которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ares_strerror`](../net.lm2#L5842):**

```lm2
net\dns\cares\ares_strerror(input_code)
```

**Реализация C:** [ares_strerror.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=ru#line-30)

Источник: [ares.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1151) · [Адаптер LMX: net.lm2:5837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-5837)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a168d376a044b0de"></a>
## `ares_threadsafety`

Была ли библиотека c-ares построена с потокобезопасностью.

### Аргументы

Без аргументов.

**Тип результата LMX:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_threadsafety ( void )
```

**Результат:** ARES_TRUE, если он создан с потокобезопасностью, ARES_FALSE, если нет.

**Форма вызова [`ares_threadsafety`](../net.lm2#L7049):**

```lm2
net\dns\cares\ares_threadsafety()
```

<a id="worked-capi_a168d376a044b0de"></a>
**Пример на LMX · `ares_threadsafety`**

Соберём входные данные для `ares_threadsafety` в одном описании метода.

```lm2
ReadAresThreadsafety:
    return: net\dns\cares\ares_bool_t
    run:
        return: net\dns\cares\ares_threadsafety()
```

При вызове `run` получим значение типа `ares_bool_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C — варианты исходников:** [ares_threads.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-415) · [ares_threads.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=ru#line-497)

Источник: [ares.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1204) · [Адаптер LMX: net.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7042) · [ares.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-1208) · [Адаптер LMX: net.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7042)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Канал асинхронного DNS-разрешения и состояние его запросов. † |
| `maxtv` | `@struct_timeval` | Предельный интервал ожидания вызывающей стороны, ограничивающий следующий тайм-аут резолвера. † |
| `tv` | `@struct_timeval` | Место записи timeval с вычисленным интервалом ожидания резолвера. † |

**Тип результата LMX:** `@struct_timeval`.

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Нативный результат:** `struct timeval *`.

**Форма вызова [`ares_timeout`](../net.lm2#L6713):**

```lm2
net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
```

**Реализация C:** [ares_timeout.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=ru#line-146)

Источник: [ares.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-914) · [Адаптер LMX: net.lm2:6704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-6704)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `version` | `@int` | Принимает числовой идентификатор версии c-ares. † |

**Тип результата LMX:** `const: @char`.

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ares_version`](../net.lm2#L7291):**

```lm2
net\dns\cares\ares_version(input_version)
```

<a id="worked-capi_c3ac82fe01cec1dd"></a>
**Пример на LMX · `ares_version`**

Сохраним адрес, возвращённый `ares_version`, и проверим его перед обращением к данным.

```lm2
const: @char: address := net\dns\cares\ares_version(version)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [ares_version.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=ru#line-29)

Источник: [ares.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=ru#line-493) · [Адаптер LMX: net.lm2:7286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-7286)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Репозиторий: cares](https://github.com/c-ares/c-ares)
