# bundles_extra:cute_net — справка по методам

Закреплённая версия исходников: `1.03`. Лицензия: zlib AND ISC AND MIT (для кода cute выбрана zlib; уведомления встроенных libhydrogen/STROBE сохранены).

<a id="example"></a>
## Пример на LMX · `cn_endpoint_equals`

Две записи содержат один адрес IPv4 `127.0.0.1` и порт 4000. Проверим, обозначают ли они одну точку подключения.

```lm2
SameEndpoint:
    net\cute_net\cn_endpoint_t: original
    net\cute_net\cn_endpoint_t: copyOfEndpoint
    return: int
    run:
        return: net\cute_net\cn_endpoint_equals(original copyOfEndpoint)
```

Результат 1 показывает, что адрес и порт совпали. Открывать соединение для сравнения не требуется.

[`cn_endpoint_equals`](#method-capi_250538f5fde876c0)

## Практические примеры

- [Разобрать адрес узла и сравнить конечные точки](#scenario-more_systems_cute_endpoint)

## Примеры вызовов

[`cn_crypto_random_bytes`](#worked-capi_289e8abe792de50c) · [`cn_server_is_client_connected`](#worked-capi_8a777f03aeffb190) · [`cn_server_pop_event`](#worked-capi_8d16859e2d296079)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

Клиент попытается подключиться ко всем серверам, указанным в token подключения, один за другим. Если ни один сервер не может быть подключен к состоянию клиента, будет установлено состояние ошибки. Вызовите `cn_client_state_get`, чтобы получить состояние клиента. После вызова `cn_client_connect` ожидаются последовательные вызовы `cn_client_update`, где `cn_client_update` выполнит подтверждение подключения и предпримет попытки подключения к вашим серверам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `connect_token` | `const: @uint8_t` | Закодированный токен подключения с разрешёнными адресами серверов, сроком действия и криптографическими данными соединения. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_client_connect`](../net.lm2#L3856):**

```lm2
net\cute_net\cn_client_connect(input_client input_connect_token)
```

**Реализация в заголовке:** [cute_net.h:8988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8988) · [Адаптер LMX: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843)

Источник: [cute_net.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-350) · [Адаптер LMX: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843) · [cute_net.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-357) · [Адаптер LMX: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3843)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_87d759b3f449d254"></a>
## `cn_client_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `port` | `uint16_t` | Port для открытия UDP socket. |
| `application_id` | `uint64_t` | Уникальное число, идентифицирующее вашу игру; значение можно выбрать произвольно. Оно должно совпадать с числом в `cn_server_create`. |
| `use_ipv6` | `native_bool` | Включать ли IPv6 для сокета. У некоторых пользователей IPv6 отключён, поэтому значение по умолчанию — false. |
| `user_allocator_context` | `@` | Контекст пользовательских средств выделения памяти; допускается NULL. |

**Тип результата LMX:** `@cn_client_t`.

```c
cn_client_t * cn_client_create ( uint16_t port , uint64_t application_id , bool use_ipv6 , void * user_allocator_context )
```

**Нативный результат:** `cn_client_t *`.

**Форма вызова [`cn_client_create`](../net.lm2#L4144):**

```lm2
net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
```

**Реализация в заголовке:** [cute_net.h:8957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8957) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131)

Источник: [cute_net.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-340) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131) · [cute_net.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-342) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131) · [cute_net.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-341) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131) · [cute_net.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-344) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131) · [cute_net.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-346) · [Адаптер LMX: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b56355158bb3c14e"></a>
## `cn_client_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

```c
void cn_client_destroy ( cn_client_t * client )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_client_destroy`](../net.lm2#L4241):**

```lm2
net\cute_net\cn_client_destroy(input_client)
```

**Реализация в заголовке:** [cute_net.h:8979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8979) · [Адаптер LMX: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

Источник: [cute_net.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-348) · [Адаптер LMX: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4ef42a1202e7ae3b"></a>
## `cn_client_disconnect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

```c
void cn_client_disconnect ( cn_client_t * client )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_client_disconnect`](../net.lm2#L4247):**

```lm2
net\cute_net\cn_client_disconnect(input_client)
```

**Реализация в заголовке:** [cute_net.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8993) · [Адаптер LMX: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

Источник: [cute_net.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-358) · [Адаптер LMX: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_74d57b9c65513642"></a>
## `cn_client_enable_network_simulator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `latency` | `double` | Базовая имитируемая задержка доставки пакета в секундах. † |
| `jitter` | `double` | Диапазон дополнительной неотрицательной случайной задержки доставки в секундах. † |
| `drop_chance` | `double` | Вероятность от нуля до единицы отбросить имитируемый исходящий пакет. † |
| `duplicate_chance` | `double` | Вероятность от нуля до единицы сохранить доставленный пакет для имитации повторной доставки. † |

```c
void cn_client_enable_network_simulator ( cn_client_t * client , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_client_enable_network_simulator`](../net.lm2#L3895):**

```lm2
net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
```

**Реализация в заголовке:** [cute_net.h:9069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9069) · [Адаптер LMX: net.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3881)

Источник: [cute_net.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-415) · [Адаптер LMX: net.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3881)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_86b66e8032b77b4d"></a>
## `cn_client_free_packet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `packet` | `@` | Освобождаемый буфер полученного пакета, ранее возвращённый cn_client_pop_packet. † |

```c
void cn_client_free_packet ( cn_client_t * client , void * packet )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_client_free_packet`](../net.lm2#L3923):**

```lm2
net\cute_net\cn_client_free_packet(input_client input_packet)
```

**Реализация в заголовке:** [cute_net.h:9030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9030) · [Адаптер LMX: net.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3916)

Источник: [cute_net.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-370) · [Адаптер LMX: net.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3916)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b1863732546e743"></a>
## `cn_client_get_incoming_kbps_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `float`.

```c
float cn_client_get_incoming_kbps_estimate ( cn_client_t * client )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_client_get_incoming_kbps_estimate`](../net.lm2#L4214):**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
```

**Реализация в заголовке:** [cute_net.h:9084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9084) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

Источник: [cute_net.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-418) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_68112a86a001af33"></a>
## `cn_client_get_outgoing_kbps_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `float`.

```c
float cn_client_get_outgoing_kbps_estimate ( cn_client_t * client )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_client_get_outgoing_kbps_estimate`](../net.lm2#L4220):**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
```

**Реализация в заголовке:** [cute_net.h:9089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9089) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

Источник: [cute_net.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-419) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_35b2ed3e009c996c"></a>
## `cn_client_get_packet_loss_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `float`.

```c
float cn_client_get_packet_loss_estimate ( cn_client_t * client )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_client_get_packet_loss_estimate`](../net.lm2#L4226):**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(input_client)
```

**Реализация в заголовке:** [cute_net.h:9074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9074) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

Источник: [cute_net.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-416) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cf0e91312d94f8e9"></a>
## `cn_client_get_rtt_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `float`.

```c
float cn_client_get_rtt_estimate ( cn_client_t * client )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_client_get_rtt_estimate`](../net.lm2#L4232):**

```lm2
net\cute_net\cn_client_get_rtt_estimate(input_client)
```

**Реализация в заголовке:** [cute_net.h:9079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9079) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

Источник: [cute_net.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-417) · [Адаптер LMX: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

Возвращает packet с сервера, если он доступен. Вы должны освободить этот packet, когда закончите, позвонив по `cn_client_free_packet`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `packet` | `@@` | Принимает буфер полученного пакета, который после использования освобождается через cn_client_free_packet. † |
| `size` | `@int` | Принимает размер содержимого полученного пакета в байтах. † |
| `was_sent_reliably` | `@native_bool` | Необязательный выходной признак использования надёжной упорядоченной доставки пакета. † |

**Тип результата LMX:** `native_bool`.

```c
bool cn_client_pop_packet ( cn_client_t * client , void * * packet , int * size , bool * was_sent_reliably )
```

**Нативный результат:** `bool`.

**Форма вызова [`cn_client_pop_packet`](../net.lm2#L3942):**

```lm2
net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
```

**Реализация в заголовке:** [cute_net.h:9015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9015) · [Адаптер LMX: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928)

Источник: [cute_net.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-365) · [Адаптер LMX: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928) · [cute_net.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-369) · [Адаптер LMX: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3928)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

Отправляет packet на сервер. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `packet` | `const: @` | Байты содержимого приложения для постановки в очередь передачи другой стороне. † |
| `size` | `int` | Число передаваемых байтов содержимого приложения. † |
| `send_reliably` | `native_bool` | Истина запрашивает доставку с подтверждением, повторными отправками и сохранением порядка; ложь — обычную ненадёжную доставку. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )
```

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_client_send`](../net.lm2#L3876):**

```lm2
net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от сервера. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

</details>

**Реализация в заголовке:** [cute_net.h:9035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9035) · [Адаптер LMX: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861)

Источник: [cute_net.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-372) · [Адаптер LMX: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861) · [cute_net.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-397) · [Адаптер LMX: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `const: @cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `cn_client_state_t`.

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Нативный результат:** `cn_client_state_t`.

**Форма вызова [`cn_client_state_get`](../net.lm2#L4272):**

```lm2
net\cute_net\cn_client_state_get(input_client)
```

**Реализация в заголовке:** [cute_net.h:9046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9046) · [Адаптер LMX: net.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4266)

Источник: [cute_net.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-413) · [Адаптер LMX: net.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `cn_client_state_t` | Состояние соединения либо ошибки клиента, для которого запрашивается читаемое имя. † |

**Тип результата LMX:** `const: @char`.

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cn_client_state_string`](../net.lm2#L3680):**

```lm2
net\cute_net\cn_client_state_string(input_state)
```

**Реализация в заголовке:** [cute_net.h:9051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9051) · [Адаптер LMX: net.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3675)

Источник: [cute_net.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-414) · [Адаптер LMX: net.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3675)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

Вы должны вызывать его для каждого игрового цикла после вызова `cn_client_connect`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `dt` | `double` | Время в секундах после предыдущего обновления для отсчёта повторных отправок, тайм-аутов и имитируемой доставки. † |
| `current_time` | `uint64_t` | Текущая метка времени Unix в секундах для проверки срока действия токена подключения. † |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_client_update`](../net.lm2#L3911):**

```lm2
net\cute_net\cn_client_update(input_client input_dt input_current_time)
```

**Реализация в заголовке:** [cute_net.h:8998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8998) · [Адаптер LMX: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900)

Источник: [cute_net.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-360) · [Адаптер LMX: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900) · [cute_net.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-363) · [Адаптер LMX: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3900)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

Генерирует криптографический ключ криптографически безопасным способом.

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cn_crypto_key_t`.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

**Нативный результат:** `cn_crypto_key_t`.

**Форма вызова `cn_crypto_generate_key`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_net.h:5388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5388) · [Описание LMX: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180)

Источник: [cute_net.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-287) · [Описание LMX: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180) · [cute_net.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-290) · [Описание LMX: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=ru#line-180)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

Заполняет buffer криптографически безопасным способом (т. е. медленным способом).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Целевой буфер для криптографически сгенерированных случайных байтов. † |
| `byte_count` | `int` | Объём данных в байтах. † |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_crypto_random_bytes`](../net.lm2#L3838):**

```lm2
net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
```

<a id="worked-capi_289e8abe792de50c"></a>
**Пример на LMX · `cn_crypto_random_bytes`**

Посчитаем вызовы `cn_crypto_random_bytes` при обработке очередного элемента.

```lm2
if: hasItem
    net\cute_net\cn_crypto_random_bytes(data byte_count)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [cute_net.h:5396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5396) · [Адаптер LMX: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831)

Источник: [cute_net.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-292) · [Адаптер LMX: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831) · [cute_net.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-295) · [Адаптер LMX: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3831)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

Создает криптографически безопасную пару ключей, используемую для облегчения использования token подключения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `public_key` | `@cn_crypto_sign_public_t` | Принимает открытый ключ проверки созданной пары ключей подписи. † |
| `secret_key` | `@cn_crypto_sign_secret_t` | Принимает секретный ключ подписи созданной пары ключей. † |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_crypto_sign_keygen`](../net.lm2#L3955):**

```lm2
net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
```

**Реализация в заголовке:** [cute_net.h:5402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5402) · [Адаптер LMX: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947)

Источник: [cute_net.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-297) · [Адаптер LMX: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947) · [cute_net.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-300) · [Адаптер LMX: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3947)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_250538f5fde876c0"></a>
## `cn_endpoint_equals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `cn_endpoint_t` | Один из двух сравниваемых сетевых адресов, включающих IP-адрес и порт. † |
| `b` | `cn_endpoint_t` | Один из двух сравниваемых сетевых адресов, включающих IP-адрес и порт. † |

**Тип результата LMX:** `int`.

```c
int cn_endpoint_equals ( cn_endpoint_t a , cn_endpoint_t b )
```

**Нативный результат:** `int`.

**Форма вызова [`cn_endpoint_equals`](../net.lm2#L3742):**

```lm2
net\cute_net\cn_endpoint_equals(input_a input_b)
```

**Реализация в заголовке:** [cute_net.h:4898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4898) · [Адаптер LMX: net.lm2:3735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3735)

Источник: [cute_net.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-279) · [Адаптер LMX: net.lm2:3735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3735)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `endpoint` | `@cn_endpoint_t` | Целевая структура сетевого адреса для разобранных IP-адреса и порта. † |
| `address_and_port_string` | `const: @char` | Текстовое представление IP-адреса и порта для разбора. † |

**Тип результата LMX:** `int`.

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Нативный результат:** `int`.

**Форма вызова [`cn_endpoint_init`](../net.lm2#L3967):**

```lm2
net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
```

**Реализация в заголовке:** [cute_net.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4817) · [Адаптер LMX: net.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3960)

Источник: [cute_net.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-277) · [Адаптер LMX: net.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3960)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_endpoint"></a>
**Разобрать адрес узла и сравнить конечные точки**

Конечная точка — IP-адрес вместе с номером порта. Разберём 127.0.0.1:4000, затем преобразуем результат обратно в текст.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCuteEndpoint:
    return: int
    run:
        net\cute_net\cn_endpoint_t: first
        net\cute_net\cn_endpoint_t: restored
        net\cute_net\cn_endpoint_t: other
        [128]char: text
        Standard\assert(net\cute_net\cn_endpoint_init(@first "127.0.0.1:4000") = 0)
        net\cute_net\cn_endpoint_to_string(first @text[0] 128)
        Standard\assert(Standard\strcmp(@text[0] "127.0.0.1:4000") = 0)
        Standard\assert(net\cute_net\cn_endpoint_init(@restored @text[0]) = 0 && net\cute_net\cn_endpoint_equals(first restored))
        Standard\assert(net\cute_net\cn_endpoint_init(@other "127.0.0.1:4001") = 0 && net\cute_net\cn_endpoint_equals(first other) = 0)
        Standard\assert(net\cute_net\cn_endpoint_init(@other "invalid") != 0)
        Standard\puts("endpoint = 127.0.0.1:4000; port change detected")
        return: 0
```

Повторный разбор даёт равную конечную точку. Адрес с портом 4001 отличается, а недопустимый текст отвергается; сокеты не открываются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_5fe3b37bea1cc0a4"></a>
## `cn_endpoint_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `endpoint` | `cn_endpoint_t` | Сетевой адрес, IP-адрес и порт которого преобразуются в текст. † |
| `buffer` | `@char` | Целевой буфер для текстового представления адреса и порта. † |
| `buffer_size` | `int` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void cn_endpoint_to_string ( cn_endpoint_t endpoint , char * buffer , int buffer_size )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_endpoint_to_string`](../net.lm2#L3826):**

```lm2
net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
```

**Реализация в заголовке:** [cute_net.h:4858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4858) · [Адаптер LMX: net.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3818)

Источник: [cute_net.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-278) · [Адаптер LMX: net.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3818)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `details` | `const: @char` | Читаемое пояснение, добавляемое к результату ошибки. † |

**Тип результата LMX:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Нативный результат:** `CN_INLINE cn_result_t`.

**Форма вызова [`cn_error_failure`](../net.lm2#L3813):**

```lm2
net\cute_net\cn_error_failure(input_details)
```

**Реализация в заголовке:** [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3808)

Источник: [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-576) · [Адаптер LMX: net.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_06b89b8b3690784a"></a>
## `cn_error_success`

### Аргументы

Без аргументов.

**Тип результата LMX:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_success ( void )
```

**Нативный результат:** `CN_INLINE cn_result_t`.

**Форма вызова [`cn_error_success`](../net.lm2#L4195):**

```lm2
net\cute_net\cn_error_success()
```

**Реализация в заголовке:** [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4190)

Источник: [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-577) · [Адаптер LMX: net.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `application_id` | `uint64_t` | Уникальное число, идентифицирующее вашу игру; значение можно выбрать произвольно. Оно должно совпадать с числом в `cn_client_create` и `cn_server_create`. |
| `creation_timestamp` | `uint64_t` | Unix timestamp текущего времени. |
| `client_to_server_key` | `const: @cn_crypto_key_t` | Уникальный key этого connect token для encryption packets клиентом и decryption packets сервером. Его можно сгенерировать через `cn_crypto_generate_key` на вашем web service. |
| `server_to_client_key` | `const: @cn_crypto_key_t` | Уникальный key этого connect token для encryption packets сервером и decryption packets клиентом. Его можно сгенерировать через `cn_crypto_generate_key` на вашем web service. |
| `expiration_timestamp` | `uint64_t` | Unix timestamp, когда этот connect token истекает и становится недействительным. |
| `handshake_timeout` | `uint32_t` | Число секунд, в течение которых connection остаётся активным во время handshake process, прежде чем client и server отклонят handshake как неудачный. |
| `address_count` | `int` | Должен быть от 1 до 32 включительно. Число addresses в `address_list`. |
| `address_list` | `const: @@char` | Список game servers длиной `address_count`, к которым client может попытаться подключиться. |
| `client_id` | `uint64_t` | Уникальный identifier клиента. |
| `user_data` | `const: @uint8_t` | Необязательный data buffer размером `CN_CONNECT_TOKEN_USER_DATA_SIZE` (256) bytes. Может быть NULL. |
| `shared_secret_key` | `const: @cn_crypto_sign_secret_t` | Этот key известен только вашему webservice и game servers. |
| `token_ptr_out` | `@uint8_t` | Pointer на ваш buffer, размер которого должен быть `CN_CONNECT_TOKEN_SIZE` bytes. |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )
```

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_generate_connect_token`](../net.lm2#L4186):**

```lm2
net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Рекомендуется настроить веб-сервис специально для того, чтобы игроки могли аутентифицироваться (входить в систему). После аутентификации веб-сервис может вызвать эту function и передать token подключения клиенту. Затем клиент может прочитать общедоступный раздел token подключения и увидеть `address_list` серверов, к которым он пытается подключиться. Затем клиент отправляет token подключения на один из этих серверов, чтобы начать подтверждение соединения. Если рукопожатие завершится успешно, клиент подключится к серверу.

token подключения защищен примитивом AEAD (https://en.wikipedia.org/wiki/Authenticated_encryption),, что означает, что token не может быть изменен или подделан до тех пор, пока не произойдет утечка `shared_secret_key`. В случае случайной утечки вашего secret key вы всегда можете создать новый и распространить его на свои веб-сервисы и игровые серверы.

</details>

**Реализация в заголовке:** [cute_net.h:5570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5570) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149)

Источник: [cute_net.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-302) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-318) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-329) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-330) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-319) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-331) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-322) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-321) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-326) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-327) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-324) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-333) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-334) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149) · [cute_net.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-332) · [Адаптер LMX: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_53e1bb4634ea748a"></a>
## `cn_is_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `cn_result_t` | Результат операции, проверяемый на успех либо ошибку. † |

**Тип результата LMX:** `native_bool`.

```c
CN_INLINE bool cn_is_error ( cn_result_t result )
```

**Нативный результат:** `CN_INLINE bool`.

**Форма вызова [`cn_is_error`](../net.lm2#L3762):**

```lm2
net\cute_net\cn_is_error(input_result)
```

**Реализация в заголовке:** [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:3757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3757)

Источник: [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-575) · [Адаптер LMX: net.lm2:3757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3757)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0550ec2dc5571007"></a>
## `cn_server_config_defaults`

### Аргументы

Без аргументов.

**Тип результата LMX:** `cn_server_config_t`.

```c
CN_INLINE cn_server_config_t cn_server_config_defaults ( void )
```

**Нативный результат:** `CN_INLINE cn_server_config_t`.

**Форма вызова [`cn_server_config_defaults`](../net.lm2#L4203):**

```lm2
net\cute_net\cn_server_config_defaults()
```

**Реализация в заголовке:** [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-446) · [Адаптер LMX: net.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4198)

Источник: [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-446) · [Адаптер LMX: net.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5afffcee93b17b95"></a>
## `cn_server_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `config` | `cn_server_config_t` | Настройки сервера с идентификатором приложения, ключами подписи, вместимостью, тайм-аутами и настройками выделителя памяти. † |

**Тип результата LMX:** `@cn_server_t`.

```c
cn_server_t * cn_server_create ( cn_server_config_t config )
```

**Нативный результат:** `cn_server_t *`.

**Форма вызова [`cn_server_create`](../net.lm2#L3783):**

```lm2
net\cute_net\cn_server_create(input_config)
```

**Реализация в заголовке:** [cute_net.h:9118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9118) · [Адаптер LMX: net.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3777)

Источник: [cute_net.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-457) · [Адаптер LMX: net.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3777)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8f6a5eb711991e9f"></a>
## `cn_server_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |

```c
void cn_server_destroy ( cn_server_t * server )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_destroy`](../net.lm2#L4256):**

```lm2
net\cute_net\cn_server_destroy(input_server)
```

**Реализация в заголовке:** [cute_net.h:9133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9133) · [Адаптер LMX: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

Источник: [cute_net.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-458) · [Адаптер LMX: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_43dae543cc2f087d"></a>
## `cn_server_disconnect_client`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |
| `notify_client` | `native_bool` | Истина запрашивает отправку клиенту уведомления об отключении. † |

```c
void cn_server_disconnect_client ( cn_server_t * server , int client_index , bool notify_client )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_disconnect_client`](../net.lm2#L4098):**

```lm2
net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
```

**Реализация в заголовке:** [cute_net.h:9283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9283) · [Адаптер LMX: net.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4090)

Источник: [cute_net.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-510) · [Адаптер LMX: net.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4090)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_812d61668d1143ec"></a>
## `cn_server_enable_network_simulator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `latency` | `double` | Базовая имитируемая задержка доставки пакета в секундах. † |
| `jitter` | `double` | Диапазон дополнительной неотрицательной случайной задержки доставки в секундах. † |
| `drop_chance` | `double` | Вероятность от нуля до единицы отбросить имитируемый исходящий пакет. † |
| `duplicate_chance` | `double` | Вероятность от нуля до единицы сохранить доставленный пакет для имитации повторной доставки. † |

```c
void cn_server_enable_network_simulator ( cn_server_t * server , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_enable_network_simulator`](../net.lm2#L4030):**

```lm2
net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
```

**Реализация в заголовке:** [cute_net.h:9311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9311) · [Адаптер LMX: net.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4017)

Источник: [cute_net.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-557) · [Адаптер LMX: net.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4017)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a3b96de2a6b48baf"></a>
## `cn_server_free_packet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |
| `data` | `@` | Буфер содержимого полученного события для освобождения после использования приложением. † |

```c
void cn_server_free_packet ( cn_server_t * server , int client_index , void * data )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_free_packet`](../net.lm2#L4111):**

```lm2
net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
```

**Реализация в заголовке:** [cute_net.h:9276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9276) · [Адаптер LMX: net.lm2:4103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4103)

Источник: [cute_net.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-507) · [Адаптер LMX: net.lm2:4103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4103)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b1f695c0e60fe5a"></a>
## `cn_server_get_incoming_kbps_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |

**Тип результата LMX:** `float`.

```c
float cn_server_get_incoming_kbps_estimate ( cn_server_t * server , int client_index )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_server_get_incoming_kbps_estimate`](../net.lm2#L4056):**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
```

**Реализация в заголовке:** [cute_net.h:9328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9328) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

Источник: [cute_net.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-560) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_33c9fc421c204c25"></a>
## `cn_server_get_outgoing_kbps_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |

**Тип результата LMX:** `float`.

```c
float cn_server_get_outgoing_kbps_estimate ( cn_server_t * server , int client_index )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_server_get_outgoing_kbps_estimate`](../net.lm2#L4062):**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
```

**Реализация в заголовке:** [cute_net.h:9334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9334) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

Источник: [cute_net.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-561) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bd9073eaade9ba85"></a>
## `cn_server_get_packet_loss_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |

**Тип результата LMX:** `float`.

```c
float cn_server_get_packet_loss_estimate ( cn_server_t * server , int client_index )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_server_get_packet_loss_estimate`](../net.lm2#L4068):**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
```

**Реализация в заголовке:** [cute_net.h:9316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9316) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

Источник: [cute_net.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-558) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5ff53d56cff5b272"></a>
## `cn_server_get_rtt_estimate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |

**Тип результата LMX:** `float`.

```c
float cn_server_get_rtt_estimate ( cn_server_t * server , int client_index )
```

**Нативный результат:** `float`.

**Форма вызова [`cn_server_get_rtt_estimate`](../net.lm2#L4074):**

```lm2
net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
```

**Реализация в заголовке:** [cute_net.h:9322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9322) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

Источник: [cute_net.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-559) · [Адаптер LMX: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4049)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a777f03aeffb190"></a>
## `cn_server_is_client_connected`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |

**Тип результата LMX:** `native_bool`.

```c
bool cn_server_is_client_connected ( cn_server_t * server , int client_index )
```

**Нативный результат:** `bool`.

**Форма вызова [`cn_server_is_client_connected`](../net.lm2#L4085):**

```lm2
net\cute_net\cn_server_is_client_connected(input_server input_client_index)
```

<a id="worked-capi_8a777f03aeffb190"></a>
**Пример на LMX · `cn_server_is_client_connected`**

Сохраним ответ `cn_server_is_client_connected` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := net\cute_net\cn_server_is_client_connected(server client_index)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [cute_net.h:9300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9300) · [Адаптер LMX: net.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4078)

Источник: [cute_net.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-538) · [Адаптер LMX: net.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4078)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

События сервера уведомляют о том, когда клиент подключается/отключается или отправляет packet payload. Когда закончите, вы должны освободить packet payload с помощью `cn_server_free_packet`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `event` | `@cn_server_event_t` | Принимает очередное событие подключения, отключения либо пакета с клиентом и соответствующими событию данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

**Нативный результат:** `bool`.

**Форма вызова [`cn_server_pop_event`](../net.lm2#L4126):**

```lm2
net\cute_net\cn_server_pop_event(input_server input_event)
```

<a id="worked-capi_8d16859e2d296079"></a>
**Пример на LMX · `cn_server_pop_event`**

Сохраним ответ `cn_server_pop_event` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := net\cute_net\cn_server_pop_event(server event)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [cute_net.h:9271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9271) · [Адаптер LMX: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116)

Источник: [cute_net.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-502) · [Адаптер LMX: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116) · [cute_net.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-506) · [Адаптер LMX: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

Отправляет packet клиенту. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `packet` | `const: @` | Байты содержимого приложения для постановки в очередь передачи другой стороне. † |
| `size` | `int` | Число передаваемых байтов содержимого приложения. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |
| `send_reliably` | `native_bool` | Истина запрашивает доставку с подтверждением, повторными отправками и сохранением порядка; ложь — обычную ненадёжную доставку. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )
```

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_server_send`](../net.lm2#L4012):**

```lm2
net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от клиента. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

</details>

**Реализация в заголовке:** [cute_net.h:9290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9290) · [Адаптер LMX: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996)

Источник: [cute_net.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-512) · [Адаптер LMX: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996) · [cute_net.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-537) · [Адаптер LMX: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3996)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

предупреждение — только для тестовых/девелоперских сборок!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `address_and_port` | `const: @char` | Общедоступные адрес и порт, сообщаемые клиентам для подключения к серверу. † |

```c
void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_set_public_ip`](../net.lm2#L3991):**

```lm2
net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если ваш сервер работает в облаке с общедоступным IP-адресом (настоятельно рекомендуется), эта function совсем не обязательна. Однако в целях тестирования многие разработчики хотят начать с переадресации портов на своей личной машине. К сожалению, современные маршрутизаторы, скорее всего, будут действовать как ваш общедоступный IP. token подключения, который использует клиент, должен использовать адрес IP маршрутизатора. Когда token открывается сервером, сервер заметит, что это локальный IP (что-то вроде 192.168.1.3)  не будет соответствовать общедоступному IP-адресу сервера, указанному в token подключения, что приведет к отключению.

Вместо этого вы можете указать сервер для сопоставления с его *локальным IP* вместо общедоступного IP. Это, конечно, ставит под угрозу всю систему безопасности, но это отличный способ начать работу, прежде чем изучать, как настроить правильный выделенный сервер с реальным общедоступным адресом IP.

Для получения дополнительной информации/context вы можете увидеть исходную проблему GitHub по этой теме: https://github.com/RandyGaul/cute_headers/issues/344.

</details>

**Реализация в заголовке:** [cute_net.h:9305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9305) · [Адаптер LMX: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984)

Источник: [cute_net.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-540) · [Адаптер LMX: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984) · [cute_net.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-555) · [Адаптер LMX: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3984)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

Запускает сервер, готовый принимать новые клиентские соединения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `address_and_port` | `const: @char` | Локальные адрес и порт, на которых сервер открывает свой сокет UDP. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_server_start`](../net.lm2#L3980):**

```lm2
net\cute_net\cn_server_start(input_server input_address_and_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обратите внимание, что не все пользователи смогут получить доступ к адресу сервера ipv6, поэтому было бы полезно также предоставить возможность подключения через ipv4.

</details>

**Реализация в заголовке:** [cute_net.h:9143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9143) · [Адаптер LMX: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972)

Источник: [cute_net.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-460) · [Адаптер LMX: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972) · [cute_net.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-3972)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7a97c4baaa8f5669"></a>
## `cn_server_stop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |

```c
void cn_server_stop ( cn_server_t * server )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_stop`](../net.lm2#L4261):**

```lm2
net\cute_net\cn_server_stop(input_server)
```

**Реализация в заголовке:** [cute_net.h:9160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9160) · [Адаптер LMX: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

Источник: [cute_net.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-467) · [Адаптер LMX: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f24880ae276fdf53"></a>
## `cn_server_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `dt` | `double` | Время в секундах после предыдущего обновления для отсчёта повторных отправок, тайм-аутов и имитируемой доставки. † |
| `current_time` | `uint64_t` | Текущая метка времени Unix в секундах для проверки срока действия токена подключения. † |

```c
void cn_server_update ( cn_server_t * server , double dt , uint64_t current_time )
```

**Нативный результат:** `void`.

**Форма вызова [`cn_server_update`](../net.lm2#L4044):**

```lm2
net\cute_net\cn_server_update(input_server input_dt input_current_time)
```

**Реализация в заголовке:** [cute_net.h:9188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9188) · [Адаптер LMX: net.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4035)

Источник: [cute_net.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-509) · [Адаптер LMX: net.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-4035)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)
