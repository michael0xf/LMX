# bundles_extra:cute_net — справка по методам

Закреплённая версия исходников: `1.03`. Лицензия: zlib AND ISC AND MIT (для кода cute выбрана zlib; уведомления встроенных libhydrogen/STROBE сохранены).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `connect_token` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

Клиент попытается подключиться ко всем серверам, указанным в token подключения, один за другим. Если ни один сервер не может быть подключен к состоянию клиента, будет установлено состояние ошибки. Вызовите `cn_client_state_get`, чтобы получить состояние клиента. После вызова `cn_client_connect` ожидаются последовательные вызовы `cn_client_update`, где `cn_client_update` выполнит подтверждение подключения и предпримет попытки подключения к вашим серверам.

**Native result:** `cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_connect(client := input_client; connect_token := input_connect_token)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)


<a id="method-capi_87d759b3f449d254"></a>
## `cn_client_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `port` | `uint16_t` | Параметр исходного C-объявления. |
| `application_id` | `uint64_t` | Параметр исходного C-объявления. |
| `use_ipv6` | `bool` | Параметр исходного C-объявления. |
| `user_allocator_context` | `void *` | Параметр исходного C-объявления. |

```c
cn_client_t * cn_client_create ( uint16_t port , uint64_t application_id , bool use_ipv6 , void * user_allocator_context )
```

**Native result:** `cn_client_t *`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_create(port := input_port; application_id := input_application_id; use_ipv6 := input_use_ipv6; user_allocator_context := input_user_allocator_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b56355158bb3c14e"></a>
## `cn_client_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
void cn_client_destroy ( cn_client_t * client )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_destroy(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ef42a1202e7ae3b"></a>
## `cn_client_disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
void cn_client_disconnect ( cn_client_t * client )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_disconnect(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_74d57b9c65513642"></a>
## `cn_client_enable_network_simulator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `latency` | `double` | Параметр исходного C-объявления. |
| `jitter` | `double` | Параметр исходного C-объявления. |
| `drop_chance` | `double` | Параметр исходного C-объявления. |
| `duplicate_chance` | `double` | Параметр исходного C-объявления. |

```c
void cn_client_enable_network_simulator ( cn_client_t * client , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_enable_network_simulator(client := input_client; latency := input_latency; jitter := input_jitter; drop_chance := input_drop_chance; duplicate_chance := input_duplicate_chance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86b66e8032b77b4d"></a>
## `cn_client_free_packet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `packet` | `void *` | Параметр исходного C-объявления. |

```c
void cn_client_free_packet ( cn_client_t * client , void * packet )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_free_packet(client := input_client; packet := input_packet)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b1863732546e743"></a>
## `cn_client_get_incoming_kbps_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
float cn_client_get_incoming_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68112a86a001af33"></a>
## `cn_client_get_outgoing_kbps_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
float cn_client_get_outgoing_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35b2ed3e009c996c"></a>
## `cn_client_get_packet_loss_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
float cn_client_get_packet_loss_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf0e91312d94f8e9"></a>
## `cn_client_get_rtt_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |

```c
float cn_client_get_rtt_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_get_rtt_estimate(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `packet` | `void * *` | Параметр исходного C-объявления. |
| `size` | `int *` | Параметр исходного C-объявления. |
| `was_sent_reliably` | `bool *` | Параметр исходного C-объявления. |

```c
bool cn_client_pop_packet ( cn_client_t * client , void * * packet , int * size , bool * was_sent_reliably )
```

Возвращает packet с сервера, если он доступен. Вы должны освободить этот packet, когда закончите, позвонив по `cn_client_free_packet`.

**Native result:** `bool`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_pop_packet(client := input_client; packet := input_packet; size := input_size; was_sent_reliably := input_was_sent_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `packet` | `const void *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `send_reliably` | `bool` | Параметр исходного C-объявления. |

```c
cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )
```

Отправляет packet на сервер. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от сервера. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

**Native result:** `cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_send(client := input_client; packet := input_packet; size := input_size; send_reliably := input_send_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `const cn_client_t *` | Параметр исходного C-объявления. |

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Native result:** `cn_client_state_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_state_get(client := input_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `state` | `cn_client_state_t` | Параметр исходного C-объявления. |

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_state_string(state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `client` | `cn_client_t *` | Параметр исходного C-объявления. |
| `dt` | `double` | Параметр исходного C-объявления. |
| `current_time` | `uint64_t` | Параметр исходного C-объявления. |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

Вы должны вызывать его для каждого игрового цикла после вызова `cn_client_connect`.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_client_update(client := input_client; dt := input_dt; current_time := input_current_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

Генерирует криптографический ключ криптографически безопасным способом.

**Native result:** `cn_crypto_key_t`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_net.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L287) · [cute_net.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |
| `byte_count` | `int` | Параметр исходного C-объявления. |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

Заполняет buffer криптографически безопасным способом (т. е. медленным способом).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_crypto_random_bytes(data := input_data; byte_count := input_byte_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L292) · [cute_net.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `public_key` | `cn_crypto_sign_public_t *` | Параметр исходного C-объявления. |
| `secret_key` | `cn_crypto_sign_secret_t *` | Параметр исходного C-объявления. |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

Создает криптографически безопасную пару ключей, используемую для облегчения использования token подключения.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_crypto_sign_keygen(public_key := input_public_key; secret_key := input_secret_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L297) · [cute_net.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300)


<a id="method-capi_250538f5fde876c0"></a>
## `cn_endpoint_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `cn_endpoint_t` | Параметр исходного C-объявления. |
| `b` | `cn_endpoint_t` | Параметр исходного C-объявления. |

```c
int cn_endpoint_equals ( cn_endpoint_t a , cn_endpoint_t b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\cute_net\cn_endpoint_equals(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `endpoint` | `cn_endpoint_t *` | Параметр исходного C-объявления. |
| `address_and_port_string` | `const char *` | Параметр исходного C-объявления. |

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\cute_net\cn_endpoint_init(endpoint := input_endpoint; address_and_port_string := input_address_and_port_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5fe3b37bea1cc0a4"></a>
## `cn_endpoint_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `endpoint` | `cn_endpoint_t` | Параметр исходного C-объявления. |
| `buffer` | `char *` | Параметр исходного C-объявления. |
| `buffer_size` | `int` | Параметр исходного C-объявления. |

```c
void cn_endpoint_to_string ( cn_endpoint_t endpoint , char * buffer , int buffer_size )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_endpoint_to_string(endpoint := input_endpoint; buffer := input_buffer; buffer_size := input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `details` | `const char *` | Параметр исходного C-объявления. |

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Native result:** `CN_INLINE cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_error_failure(details := input_details)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L576)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06b89b8b3690784a"></a>
## `cn_error_success`

### Аргументы

Без аргументов.

```c
CN_INLINE cn_result_t cn_error_success ( void )
```

**Native result:** `CN_INLINE cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_error_success()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cute_net.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L577)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `application_id` | `uint64_t` | Параметр исходного C-объявления. |
| `creation_timestamp` | `uint64_t` | Параметр исходного C-объявления. |
| `client_to_server_key` | `const cn_crypto_key_t *` | Параметр исходного C-объявления. |
| `server_to_client_key` | `const cn_crypto_key_t *` | Параметр исходного C-объявления. |
| `expiration_timestamp` | `uint64_t` | Параметр исходного C-объявления. |
| `handshake_timeout` | `uint32_t` | Параметр исходного C-объявления. |
| `address_count` | `int` | Параметр исходного C-объявления. |
| `address_list` | `const char * *` | Параметр исходного C-объявления. |
| `client_id` | `uint64_t` | Параметр исходного C-объявления. |
| `user_data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `shared_secret_key` | `const cn_crypto_sign_secret_t *` | Параметр исходного C-объявления. |
| `token_ptr_out` | `uint8_t *` | Параметр исходного C-объявления. |

```c
cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )
```

Создает token подключения, который клиенты могут использовать для аутентификации и безопасного подключения к серверу. Вы можете использовать эту function всякий раз, когда проверенный клиент хочет присоединиться к вашим игровым серверам.

Рекомендуется настроить веб-сервис специально для того, чтобы игроки могли аутентифицироваться (входить в систему). После аутентификации веб-сервис может вызвать эту function и передать token подключения клиенту. Затем клиент может прочитать общедоступный раздел token подключения и увидеть `address_list` серверов, к которым он пытается подключиться. Затем клиент отправляет token подключения на один из этих серверов, чтобы начать подтверждение соединения. Если рукопожатие завершится успешно, клиент подключится к серверу.

token подключения защищен примитивом AEAD (https://en.wikipedia.org/wiki/Authenticated_encryption),, что означает, что token не может быть изменен или подделан до тех пор, пока не произойдет утечка `shared_secret_key`. В случае случайной утечки вашего secret key вы всегда можете создать новый и распространить его на свои веб-сервисы и игровые серверы.

**Native result:** `cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_generate_connect_token(application_id := input_application_id; creation_timestamp := input_creation_timestamp; client_to_server_key := input_client_to_server_key; server_to_client_key := input_server_to_client_key; expiration_timestamp := input_expiration_timestamp; handshake_timeout := input_handshake_timeout; address_count := input_address_count; address_list := input_address_list; client_id := input_client_id; user_data := input_user_data; shared_secret_key := input_shared_secret_key; token_ptr_out := input_token_ptr_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318)


<a id="method-capi_53e1bb4634ea748a"></a>
## `cn_is_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `cn_result_t` | Параметр исходного C-объявления. |

```c
CN_INLINE bool cn_is_error ( cn_result_t result )
```

**Native result:** `CN_INLINE bool`.

**Форма вызова:**

```lm2
net\cute_net\cn_is_error(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L575)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0550ec2dc5571007"></a>
## `cn_server_config_defaults`

### Аргументы

Без аргументов.

```c
CN_INLINE cn_server_config_t cn_server_config_defaults ( void )
```

**Native result:** `CN_INLINE cn_server_config_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_config_defaults()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5afffcee93b17b95"></a>
## `cn_server_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `cn_server_config_t` | Параметр исходного C-объявления. |

```c
cn_server_t * cn_server_create ( cn_server_config_t config )
```

**Native result:** `cn_server_t *`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_create(config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f6a5eb711991e9f"></a>
## `cn_server_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |

```c
void cn_server_destroy ( cn_server_t * server )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_destroy(server := input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43dae543cc2f087d"></a>
## `cn_server_disconnect_client`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |
| `notify_client` | `bool` | Параметр исходного C-объявления. |

```c
void cn_server_disconnect_client ( cn_server_t * server , int client_index , bool notify_client )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_disconnect_client(server := input_server; client_index := input_client_index; notify_client := input_notify_client)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_812d61668d1143ec"></a>
## `cn_server_enable_network_simulator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `latency` | `double` | Параметр исходного C-объявления. |
| `jitter` | `double` | Параметр исходного C-объявления. |
| `drop_chance` | `double` | Параметр исходного C-объявления. |
| `duplicate_chance` | `double` | Параметр исходного C-объявления. |

```c
void cn_server_enable_network_simulator ( cn_server_t * server , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_enable_network_simulator(server := input_server; latency := input_latency; jitter := input_jitter; drop_chance := input_drop_chance; duplicate_chance := input_duplicate_chance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3b96de2a6b48baf"></a>
## `cn_server_free_packet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
void cn_server_free_packet ( cn_server_t * server , int client_index , void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_free_packet(server := input_server; client_index := input_client_index; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b1f695c0e60fe5a"></a>
## `cn_server_get_incoming_kbps_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |

```c
float cn_server_get_incoming_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(server := input_server; client_index := input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33c9fc421c204c25"></a>
## `cn_server_get_outgoing_kbps_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |

```c
float cn_server_get_outgoing_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(server := input_server; client_index := input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd9073eaade9ba85"></a>
## `cn_server_get_packet_loss_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |

```c
float cn_server_get_packet_loss_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(server := input_server; client_index := input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ff53d56cff5b272"></a>
## `cn_server_get_rtt_estimate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |

```c
float cn_server_get_rtt_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_get_rtt_estimate(server := input_server; client_index := input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a777f03aeffb190"></a>
## `cn_server_is_client_connected`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |

```c
bool cn_server_is_client_connected ( cn_server_t * server , int client_index )
```

**Native result:** `bool`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_is_client_connected(server := input_server; client_index := input_client_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `event` | `cn_server_event_t *` | Параметр исходного C-объявления. |

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

События сервера уведомляют о том, когда клиент подключается/отключается или отправляет packet payload. Когда закончите, вы должны освободить packet payload с помощью `cn_server_free_packet`.

**Native result:** `bool`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_pop_event(server := input_server; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `packet` | `const void *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `client_index` | `int` | Параметр исходного C-объявления. |
| `send_reliably` | `bool` | Параметр исходного C-объявления. |

```c
cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )
```

Отправляет packet клиенту. Если размер packet слишком велик (более 1 КБ), он будет разделен и отправлен на более мелкие фрагменты.

Значение `send_reliably` true означает, что packet будет отправлен надежно в порядке относительно других надежных packet. При потере packet packet будет отправляться непрерывно до тех пор, пока не будет получено подтверждение от клиента. Ложь означает отправку типичного packet UDP без каких-либо специальных механизмов, касающихся потери packet.

Надежные packet значительно дороже ненадежных, поэтому старайтесь отправлять любые данные, которые могут быть потеряны из-за потери packet, как ненадежный packet. Конечно, некоторые packet необходимо отправить, поэтому надежность является подходящей. В целях оптимизации некоторые виды данных, например частые обновления преобразований, могут отправляться ненадежно.

Возвращает результат ошибки, если packet по какой-либо причине не может быть поставлен в очередь. Обычно это означает, что вы отправляете слишком много данных на другой конец и вам нужно замедлиться.

важное примечание. Если вы отправляете надежные packet, вы _MUST_ отправляете packet как на сервер, так и на клиент. Требуется двусторонняя связь. Если вы отправляете надежные packet только в одну сторону, он никогда не получит ответа от другого конца, благополучно ли прибыли эти packet, и вы остановите соединение. Рекомендуется постоянно отправлять packet туда и обратно на каждом игровом тике. Каждый packet может подтвердить 32 другие packet, поэтому, как правило, убедитесь, что вы отправляете хотя бы один packet на каждый полученный 16.

**Native result:** `cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_send(server := input_server; packet := input_packet; size := input_size; client_index := input_client_index; send_reliably := input_send_reliably)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `address_and_port` | `const char *` | Параметр исходного C-объявления. |

```c
void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )
```

предупреждение — только для тестовых/девелоперских сборок!

Если ваш сервер работает в облаке с общедоступным IP-адресом (настоятельно рекомендуется), эта function совсем не обязательна. Однако в целях тестирования многие разработчики хотят начать с переадресации портов на своей личной машине. К сожалению, современные маршрутизаторы, скорее всего, будут действовать как ваш общедоступный IP. token подключения, который использует клиент, должен использовать адрес IP маршрутизатора. Когда token открывается сервером, сервер заметит, что это локальный IP (что-то вроде 192.168.1.3)  не будет соответствовать общедоступному IP-адресу сервера, указанному в token подключения, что приведет к отключению.

Вместо этого вы можете указать сервер для сопоставления с его *локальным IP* вместо общедоступного IP. Это, конечно, ставит под угрозу всю систему безопасности, но это отличный способ начать работу, прежде чем изучать, как настроить правильный выделенный сервер с реальным общедоступным адресом IP.

Для получения дополнительной информации/context вы можете увидеть исходную проблему GitHub по этой теме: https://github.com/RandyGaul/cute_headers/issues/344.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_set_public_ip(server := input_server; address_and_port := input_address_and_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `address_and_port` | `const char *` | Параметр исходного C-объявления. |

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

Запускает сервер, готовый принимать новые клиентские соединения.

Обратите внимание, что не все пользователи смогут получить доступ к адресу сервера ipv6, поэтому было бы полезно также предоставить возможность подключения через ipv4.

**Native result:** `cn_result_t`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_start(server := input_server; address_and_port := input_address_and_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)


<a id="method-capi_7a97c4baaa8f5669"></a>
## `cn_server_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |

```c
void cn_server_stop ( cn_server_t * server )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_stop(server := input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f24880ae276fdf53"></a>
## `cn_server_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `server` | `cn_server_t *` | Параметр исходного C-объявления. |
| `dt` | `double` | Параметр исходного C-объявления. |
| `current_time` | `uint64_t` | Параметр исходного C-объявления. |

```c
void cn_server_update ( cn_server_t * server , double dt , uint64_t current_time )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\cute_net\cn_server_update(server := input_server; dt := input_dt; current_time := input_current_time)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
