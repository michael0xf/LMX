# bundles_extra:cute_net — справка по методам

Закреплённая версия исходников: `1.03`. Лицензия: zlib AND ISC AND MIT (для кода cute выбрана zlib; уведомления встроенных libhydrogen/STROBE сохранены).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `connect_token` | `const_uint8_t_ptr` | Закодированный токен подключения с разрешёнными адресами серверов, сроком действия и криптографическими данными соединения. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

Клиент попытается подключиться ко всем серверам, указанным в token подключения, один за другим. Если ни один сервер не может быть подключен к состоянию клиента, будет установлено состояние ошибки. Вызовите `cn_client_state_get`, чтобы получить состояние клиента. После вызова `cn_client_connect` ожидаются последовательные вызовы `cn_client_update`, где `cn_client_update` выполнит подтверждение подключения и предпримет попытки подключения к вашим серверам.

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_client_connect`](../net.lm2#L3825):**

```lm2
net\cute_net\cn_client_connect(input_client input_connect_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:8988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8988)

Источник: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)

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

**Форма вызова [`cn_client_create`](../net.lm2#L4100):**

```lm2
net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:8957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8957)

Источник: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340) · [cute_net.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L342) · [cute_net.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L341) · [cute_net.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L344) · [cute_net.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L346)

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

**Форма вызова [`cn_client_destroy`](../net.lm2#L4192):**

```lm2
net\cute_net\cn_client_destroy(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:8979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8979)

Источник: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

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

**Форма вызова [`cn_client_disconnect`](../net.lm2#L4197):**

```lm2
net\cute_net\cn_client_disconnect(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8993)

Источник: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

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

**Форма вызова [`cn_client_enable_network_simulator`](../net.lm2#L3860):**

```lm2
net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9069)

Источник: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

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

**Форма вызова [`cn_client_free_packet`](../net.lm2#L3885):**

```lm2
net\cute_net\cn_client_free_packet(input_client input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9030)

Источник: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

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

**Форма вызова [`cn_client_get_incoming_kbps_estimate`](../net.lm2#L4169):**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9084)

Источник: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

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

**Форма вызова [`cn_client_get_outgoing_kbps_estimate`](../net.lm2#L4174):**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9089)

Источник: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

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

**Форма вызова [`cn_client_get_packet_loss_estimate`](../net.lm2#L4179):**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9074)

Источник: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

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

**Форма вызова [`cn_client_get_rtt_estimate`](../net.lm2#L4184):**

```lm2
net\cute_net\cn_client_get_rtt_estimate(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9079)

Источник: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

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

Возвращает packet с сервера, если он доступен. Вы должны освободить этот packet, когда закончите, позвонив по `cn_client_free_packet`.

**Нативный результат:** `bool`.

**Форма вызова [`cn_client_pop_packet`](../net.lm2#L3903):**

```lm2
net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9015)

Источник: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `packet` | `const_void_ptr` | Байты содержимого приложения для постановки в очередь передачи другой стороне. † |
| `size` | `int` | Число передаваемых байтов содержимого приложения. † |
| `send_reliably` | `native_bool` | Истина запрашивает доставку с подтверждением, повторными отправками и сохранением порядка; ложь — обычную ненадёжную доставку. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )
```

Отправляет packet на сервер. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от сервера. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_client_send`](../net.lm2#L3843):**

```lm2
net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9035)

Источник: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@const_cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |

**Тип результата LMX:** `cn_client_state_t`.

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Нативный результат:** `cn_client_state_t`.

**Форма вызова [`cn_client_state_get`](../net.lm2#L4221):**

```lm2
net\cute_net\cn_client_state_get(input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9046)

Источник: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `cn_client_state_t` | Состояние соединения либо ошибки клиента, для которого запрашивается читаемое имя. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Нативный результат:** `const char *`.

**Форма вызова [`cn_client_state_string`](../net.lm2#L3622):**

```lm2
net\cute_net\cn_client_state_string(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9051)

Источник: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `client` | `@cn_client_t` | Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов. † |
| `dt` | `double` | Время в секундах после предыдущего обновления для отсчёта повторных отправок, тайм-аутов и имитируемой доставки. † |
| `current_time` | `uint64_t` | Текущая метка времени Unix в секундах для проверки срока действия токена подключения. † |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

Вы должны вызывать его для каждого игрового цикла после вызова `cn_client_connect`.

**Нативный результат:** `void`.

**Форма вызова [`cn_client_update`](../net.lm2#L3874):**

```lm2
net\cute_net\cn_client_update(input_client input_dt input_current_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:8998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-8998)

Источник: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cn_crypto_key_t`.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

Генерирует криптографический ключ криптографически безопасным способом.

**Нативный результат:** `cn_crypto_key_t`.

**Форма вызова `cn_crypto_generate_key`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_net.h:5388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5388)

Источник: [cute_net.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L287) · [cute_net.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Целевой буфер для криптографически сгенерированных случайных байтов. † |
| `byte_count` | `int` | Объём данных в байтах. † |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

Заполняет buffer криптографически безопасным способом (т. е. медленным способом).

**Нативный результат:** `void`.

**Форма вызова [`cn_crypto_random_bytes`](../net.lm2#L3809):**

```lm2
net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:5396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5396)

Источник: [cute_net.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L292) · [cute_net.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `public_key` | `@cn_crypto_sign_public_t` | Принимает открытый ключ проверки созданной пары ключей подписи. † |
| `secret_key` | `@cn_crypto_sign_secret_t` | Принимает секретный ключ подписи созданной пары ключей. † |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

Создает криптографически безопасную пару ключей, используемую для облегчения использования token подключения.

**Нативный результат:** `void`.

**Форма вызова [`cn_crypto_sign_keygen`](../net.lm2#L3915):**

```lm2
net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:5402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5402)

Источник: [cute_net.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L297) · [cute_net.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300)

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

**Форма вызова [`cn_endpoint_equals`](../net.lm2#L3684):**

```lm2
net\cute_net\cn_endpoint_equals(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:4898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4898)

Источник: [cute_net.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `endpoint` | `@cn_endpoint_t` | Целевая структура сетевого адреса для разобранных IP-адреса и порта. † |
| `address_and_port_string` | `const_char_ptr` | Текстовое представление IP-адреса и порта для разбора. † |

**Тип результата LMX:** `int`.

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Нативный результат:** `int`.

**Форма вызова [`cn_endpoint_init`](../net.lm2#L3927):**

```lm2
net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4817)

Источник: [cute_net.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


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

**Форма вызова [`cn_endpoint_to_string`](../net.lm2#L3797):**

```lm2
net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:4858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-4858)

Источник: [cute_net.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `details` | `const_char_ptr` | Читаемое пояснение, добавляемое к результату ошибки. † |

**Тип результата LMX:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Нативный результат:** `CN_INLINE cn_result_t`.

**Форма вызова [`cn_error_failure`](../net.lm2#L3754):**

```lm2
net\cute_net\cn_error_failure(input_details)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-576)

Источник: [cute_net.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L576)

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

**Форма вызова [`cn_error_success`](../net.lm2#L4151):**

```lm2
net\cute_net\cn_error_success()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-577)

Источник: [cute_net.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L577)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `application_id` | `uint64_t` | Уникальное число, идентифицирующее вашу игру; значение можно выбрать произвольно. Оно должно совпадать с числом в `cn_client_create` и `cn_server_create`. |
| `creation_timestamp` | `uint64_t` | Unix timestamp текущего времени. |
| `client_to_server_key` | `@const_cn_crypto_key_t` | Уникальный key этого connect token для encryption packets клиентом и decryption packets сервером. Его можно сгенерировать через `cn_crypto_generate_key` на вашем web service. |
| `server_to_client_key` | `@const_cn_crypto_key_t` | Уникальный key этого connect token для encryption packets сервером и decryption packets клиентом. Его можно сгенерировать через `cn_crypto_generate_key` на вашем web service. |
| `expiration_timestamp` | `uint64_t` | Unix timestamp, когда этот connect token истекает и становится недействительным. |
| `handshake_timeout` | `uint32_t` | Число секунд, в течение которых connection остаётся активным во время handshake process, прежде чем client и server отклонят handshake как неудачный. |
| `address_count` | `int` | Должен быть от 1 до 32 включительно. Число addresses в `address_list`. |
| `address_list` | `const_char_ptr_ptr` | Список game servers длиной `address_count`, к которым client может попытаться подключиться. |
| `client_id` | `uint64_t` | Уникальный identifier клиента. |
| `user_data` | `const_uint8_t_ptr` | Необязательный data buffer размером `CN_CONNECT_TOKEN_USER_DATA_SIZE` (256) bytes. Может быть NULL. |
| `shared_secret_key` | `@const_cn_crypto_sign_secret_t` | Этот key известен только вашему webservice и game servers. |
| `token_ptr_out` | `@uint8_t` | Pointer на ваш buffer, размер которого должен быть `CN_CONNECT_TOKEN_SIZE` bytes. |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )
```

Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

Рекомендуется настроить веб-сервис специально для того, чтобы игроки могли аутентифицироваться (входить в систему). После аутентификации веб-сервис может вызвать эту function и передать token подключения клиенту. Затем клиент может прочитать общедоступный раздел token подключения и увидеть `address_list` серверов, к которым он пытается подключиться. Затем клиент отправляет token подключения на один из этих серверов, чтобы начать подтверждение соединения. Если рукопожатие завершится успешно, клиент подключится к серверу.

token подключения защищен примитивом AEAD (https://en.wikipedia.org/wiki/Authenticated_encryption),, что означает, что token не может быть изменен или подделан до тех пор, пока не произойдет утечка `shared_secret_key`. В случае случайной утечки вашего secret key вы всегда можете создать новый и распространить его на свои веб-сервисы и игровые серверы.

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_generate_connect_token`](../net.lm2#L4142):**

```lm2
net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:5570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-5570)

Источник: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318) · [cute_net.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L329) · [cute_net.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L330) · [cute_net.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L319) · [cute_net.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L331) · [cute_net.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L322) · [cute_net.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L321) · [cute_net.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L326) · [cute_net.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L327) · [cute_net.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L324) · [cute_net.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L333) · [cute_net.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L334) · [cute_net.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L332)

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

**Форма вызова [`cn_is_error`](../net.lm2#L3704):**

```lm2
net\cute_net\cn_is_error(input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-575)

Источник: [cute_net.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L575)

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

**Форма вызова [`cn_server_config_defaults`](../net.lm2#L4159):**

```lm2
net\cute_net\cn_server_config_defaults()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-446)

Источник: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`cn_server_create`](../net.lm2#L3724):**

```lm2
net\cute_net\cn_server_create(input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9118)

Источник: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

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

**Форма вызова [`cn_server_destroy`](../net.lm2#L4206):**

```lm2
net\cute_net\cn_server_destroy(input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9133)

Источник: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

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

**Форма вызова [`cn_server_disconnect_client`](../net.lm2#L4055):**

```lm2
net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9283)

Источник: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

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

**Форма вызова [`cn_server_enable_network_simulator`](../net.lm2#L3988):**

```lm2
net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9311)

Источник: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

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

**Форма вызова [`cn_server_free_packet`](../net.lm2#L4068):**

```lm2
net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9276)

Источник: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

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

**Форма вызова [`cn_server_get_incoming_kbps_estimate`](../net.lm2#L4013):**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9328)

Источник: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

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

**Форма вызова [`cn_server_get_outgoing_kbps_estimate`](../net.lm2#L4019):**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9334)

Источник: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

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

**Форма вызова [`cn_server_get_packet_loss_estimate`](../net.lm2#L4025):**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9316)

Источник: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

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

**Форма вызова [`cn_server_get_rtt_estimate`](../net.lm2#L4031):**

```lm2
net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9322)

Источник: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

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

**Форма вызова [`cn_server_is_client_connected`](../net.lm2#L4042):**

```lm2
net\cute_net\cn_server_is_client_connected(input_server input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9300)

Источник: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `event` | `@cn_server_event_t` | Принимает очередное событие подключения, отключения либо пакета с клиентом и соответствующими событию данными. † |

**Тип результата LMX:** `native_bool`.

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

События сервера уведомляют о том, когда клиент подключается/отключается или отправляет packet payload. Когда закончите, вы должны освободить packet payload с помощью `cn_server_free_packet`.

**Нативный результат:** `bool`.

**Форма вызова [`cn_server_pop_event`](../net.lm2#L4082):**

```lm2
net\cute_net\cn_server_pop_event(input_server input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9271)

Источник: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `packet` | `const_void_ptr` | Байты содержимого приложения для постановки в очередь передачи другой стороне. † |
| `size` | `int` | Число передаваемых байтов содержимого приложения. † |
| `client_index` | `int` | Индекс записи подключённого клиента, к которому относится операция. † |
| `send_reliably` | `native_bool` | Истина запрашивает доставку с подтверждением, повторными отправками и сохранением порядка; ложь — обычную ненадёжную доставку. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )
```

Отправляет packet клиенту. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от клиента. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_server_send`](../net.lm2#L3971):**

```lm2
net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9290)

Источник: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `address_and_port` | `const_char_ptr` | Общедоступные адрес и порт, сообщаемые клиентам для подключения к серверу. † |

```c
void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )
```

предупреждение — только для тестовых/девелоперских сборок!

Если ваш сервер работает в облаке с общедоступным IP-адресом (настоятельно рекомендуется), эта function совсем не обязательна. Однако в целях тестирования многие разработчики хотят начать с переадресации портов на своей личной машине. К сожалению, современные маршрутизаторы, скорее всего, будут действовать как ваш общедоступный IP. token подключения, который использует клиент, должен использовать адрес IP маршрутизатора. Когда token открывается сервером, сервер заметит, что это локальный IP (что-то вроде 192.168.1.3)  не будет соответствовать общедоступному IP-адресу сервера, указанному в token подключения, что приведет к отключению.

Вместо этого вы можете указать сервер для сопоставления с его *локальным IP* вместо общедоступного IP. Это, конечно, ставит под угрозу всю систему безопасности, но это отличный способ начать работу, прежде чем изучать, как настроить правильный выделенный сервер с реальным общедоступным адресом IP.

Для получения дополнительной информации/context вы можете увидеть исходную проблему GitHub по этой теме: https://github.com/RandyGaul/cute_headers/issues/344.

**Нативный результат:** `void`.

**Форма вызова [`cn_server_set_public_ip`](../net.lm2#L3951):**

```lm2
net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9305)

Источник: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@cn_server_t` | Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов. † |
| `address_and_port` | `const_char_ptr` | Локальные адрес и порт, на которых сервер открывает свой сокет UDP. † |

**Тип результата LMX:** `cn_result_t`.

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

Запускает сервер, готовый принимать новые клиентские соединения.

Обратите внимание, что не все пользователи смогут получить доступ к адресу сервера ipv6, поэтому было бы полезно также предоставить возможность подключения через ipv4.

**Нативный результат:** `cn_result_t`.

**Форма вызова [`cn_server_start`](../net.lm2#L3940):**

```lm2
net\cute_net\cn_server_start(input_server input_address_and_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9143)

Источник: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)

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

**Форма вызова [`cn_server_stop`](../net.lm2#L4211):**

```lm2
net\cute_net\cn_server_stop(input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9160)

Источник: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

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

**Форма вызова [`cn_server_update`](../net.lm2#L4001):**

```lm2
net\cute_net\cn_server_update(input_server input_dt input_current_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_net.h:9188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=ru#line-9188)

Источник: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: UDP](https://ru.wikipedia.org/wiki/UDP) · [Репозиторий: cute_net](https://github.com/RandyGaul/cute_headers)
