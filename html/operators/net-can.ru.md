# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\can`.

CAN передаёт короткие кадры с идентификаторами. Сначала настраивают транспорт и адресацию, затем помещают исходящие данные в очередь и обрабатывают принятые кадры. Контрольная сумма и идентификатор типа связывают кадры с форматом сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcanard | [Справка](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L877) | Транспорт Cyphal/CAN и версионированные типы данных с явными подписками, временем жизни передач и аллокаторами. |

## Содержание

- [Кадры и передача](#purpose-frames)
- [Фильтры и адресация](#purpose-filters)
- [Каналы и параметры](#purpose-connection)

<a id="purpose-frames"></a>
## Кадры и передача

Кадры поступают в очередь отправки или обработку приёма с идентификатором и полезными байтами.

`self` — Canard instance. `timestamp` — монотонное время приёма в микросекундах; `iface_index` выбирает интерфейс. `extended_can_id` содержит 29-битный CAN ID, `can_data` — payload кадра.

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1159)

  True if successfully processed, false if any of the arguments are invalid. Other failures are reported via the counters. This function should not be invoked from the callbacks. Subscription callbacks may run synchronously before this function returns. The lifetime of can_data can end after this function returns. Dominant steady-state cost is log-time subscription/session lookup; RX memory is allocated only when new state is needed, and multi-frame payload ownership is transferred via origin.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_ingest_frame(self := input_self; timestamp := input_timestamp; iface_index := input_iface_index; extended_can_id := input_extended_can_id; can_data := input_can_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:422](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L422) · [canard.h:429](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_458b5233f44f5823).

<a id="purpose-filters"></a>
## Фильтры и адресация

Фильтр выбирает принимаемые идентификаторы; адресация связывает кадры с узлами и видами сообщений.

`self` выбирает Canard instance; `node_id` задаёт локальный node ID по правилам используемой версии протокола.

- [`net\can\canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1294)

  This can be invoked after initialization to manually assign the desired node-ID. This does not disable the occupancy/collision monitoring; the assigned ID will be changed if a collision is found. Started multi-frame TX continuations are canceled and filter reconfiguration is scheduled at next canard_poll(). Anonymous node-ID is not allowed. Zero is fine only if compatibility with legacy protocol is not needed. Returns false if any of the arguments are invalid.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_set_node_id(self := input_self; node_id := input_node_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:404](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L404) · [canard.h:409](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_746362f4d7058aec).

<a id="purpose-connection"></a>
## Каналы и параметры

Параметры транспорта задают размеры, идентификаторы и рабочие ограничения канала.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`self` — Canard instance, ресурсы которого освобождаются через установленный memory interface.

- [`net\can\canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L887)

  The application MUST destroy all subscriptions before invoking this (this is asserted). The application MUST also release all retained TX frame views before invoking this. The TX queue will be purged automatically if not empty.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_destroy(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:399](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L399) · [canard.h:402](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_6517eaa0e95eb228).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `subscription`, `vtable`, `user_context`, `obj` | Self хранит состояние Canard; subscription — объект подписки с callbacks из vtable. User_context сопровождает отправляемую передачу. Obj — участок с изменяемым счётчиком ссылок. |
| `deadline`, `transfer_id_timeout` | Deadline — предельное время отправки, transfer_id_timeout — интервал различения transfer ID; оба используют микросекунды. |
| `tx_ready_iface_bitmap`, `iface_bitmap` | Битовые маски интерфейсов: tx_ready_iface_bitmap сообщает готовность передачи, iface_bitmap выбирает интерфейсы публикации. |
| `kind`, `port_id`, `subject_id`, `service_id`, `server_node_id`, `client_node_id`, `priority`, `transfer_id` | Kind и port_id выбирают подписку; subject/service ID — порт сообщения/службы, node ID — получателя запроса/ответа. Priority и transfer_id относятся к отправляемой передаче. |
| `payload`, `extent` | Payload — цепочка отправляемых байтов. Extent ограничивает объём payload, сохраняемый при приёме, в байтах. |
| `data_type_signature`, `data_type_id`, `crc_seed` | Для UAVCAN v0 data_type_id выбирает тип сообщения/службы; data_type_signature преобразуется в crc_seed для проверки передачи. |

- [`net\can\canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1372)

  Returns the installed subscription if found, otherwise NULL. Invalid kind values also return NULL. Complexity is log-time in the subscription set of the requested kind.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_find_subscription(self := input_self; kind := input_kind; port_id := input_port_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:540](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L540) · [canard.h:542](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_73fbbec55f05cc4f).

- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L920)

  Returns a bitmap of interfaces that have pending transmissions. This is useful for IO multiplexing.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_pending_ifaces(self := input_self)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:419](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L419) · [canard.h:420](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_f2b5fba630c4bf1f).

- [`net\can\canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1307)

  This must be invoked periodically to ensure liveliness. The function must be called asap once any of the interfaces for which there are pending outgoing transfers become writable, and not less frequently than once in a few milliseconds. The invocation rate defines the resolution of deadline handling. Work is proportional to expired/pending TX work; dirty RX filters may add subscription-dependent one-time cost. This is also where deferred hardware filter reconfiguration is attempted.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_poll(self := input_self; tx_ready_iface_bitmap := input_tx_ready_iface_bitmap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:411](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L411) · [canard.h:417](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_0fa886432a59bebe).

- [`net\can\canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1206)

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_publish_13b(self := input_self; deadline := input_deadline; iface_bitmap := input_iface_bitmap; priority := input_priority; subject_id := input_subject_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:465](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_8a00fee45bf17b3d).

- [`net\can\canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1222)

  Enqueue a message transfer on the specified interfaces. Use CANARD_IFACE_BITMAP_ALL to send on all interfaces. The bitmap is ANDed with the node's available interfaces set at init; a transfer targeting no available interface is enqueued nowhere and false is returned. Message ordering observed on the bus is guaranteed per subject as long as the priority of later messages is not higher (numerically not lower) than that of earlier messages. The context is passed into the tx() vtable function.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_publish_16b(self := input_self; deadline := input_deadline; iface_bitmap := input_iface_bitmap; priority := input_priority; subject_id := input_subject_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:444](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L444) · [canard.h:457](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e58831eb81f471a7).

- [`net\can\canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1017)

  Release a TX frame retained earlier. self shall own the underlying tx_frame resource. This is not applicable to RX payload views.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_refcount_dec(self := input_self; obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:440](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L440) · [canard.h:442](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e3ddba7cf40ddc84).

- [`net\can\canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L899)

  Retain a TX frame view obtained from tx() so it may outlive the callback and the TX queue entry. The retained view must be released before canard_destroy() is invoked on the owning instance. This is not applicable to RX payload views.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_refcount_inc(obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:435](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L435) · [canard.h:438](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e575c723ba17d47c).

- [`net\can\canard_request`](../../docs/core_catalog/bindings/net.lm2#L1004)

  Enqueue a service request on all ifaces; other semantics, failure modes, and memory model match canard_publish().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_request(self := input_self; deadline := input_deadline; priority := input_priority; service_id := input_service_id; server_node_id := input_server_node_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:474](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L474) · [canard.h:475](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_f80451e2c334d396).

- [`net\can\canard_respond`](../../docs/core_catalog/bindings/net.lm2#L979)

  Enqueue a service response on all ifaces; other semantics, failure modes, and memory model match canard_publish().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_respond(self := input_self; deadline := input_deadline; priority := input_priority; service_id := input_service_id; client_node_id := input_client_node_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:484](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L484) · [canard.h:485](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_ad6fb6be0c2e7b5c).

- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1265)

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_subscribe_13b(self := input_self; subscription := input_subscription; subject_id := input_subject_id; extent := input_extent; transfer_id_timeout := input_transfer_id_timeout; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:510](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_429562ab10d6ee24).

- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1278)

  Register a new subscription on a subject with 13-bit or 16-bit ID. There may be at most one subscription per subject-ID under each ID size; IDs of different sizes do not collide. The subscription instance must not be moved while in use.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_subscribe_16b(self := input_self; subscription := input_subscription; subject_id := input_subject_id; extent := input_extent; transfer_id_timeout := input_transfer_id_timeout; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:494](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L494) · [canard.h:504](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_9818ddd012a577a6).

- [`net\can\canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1246)

  Unicast transfers in Cyphal/CAN v1.1 are supposed to be modeled as requests to service-ID 511, with a 128-element array of transfer-ID counters, one per remote. Some large nonzero transfer-ID timeout is required to satisfy the deduplication requirement. This is outside of the scope of this library so it's not implemented here. There may be at most one request subscription per service-ID. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_subscribe_request(self := input_self; subscription := input_subscription; service_id := input_service_id; extent := input_extent; transfer_id_timeout := input_transfer_id_timeout; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:517](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L517) · [canard.h:523](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_33b0b9606b7943bd).

- [`net\can\canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L953)

  There may be at most one response subscription per service-ID. Response transfers necessarily have a zero transfer-ID timeout: https://github.com/OpenCyphal/libcanard/issues/247. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_subscribe_response(self := input_self; subscription := input_subscription; service_id := input_service_id; extent := input_extent; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:530](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L530) · [canard.h:534](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_9b821bbc59d88c26).

- [`net\can\canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1085)

  This can be used to undo all kinds of subscriptions, incl. v0. Complexity is log-time in the subscription set plus linear in the number of remote sessions owned by it.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_unsubscribe(self := input_self; subscription := input_subscription)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:546](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L546) · [canard.h:548](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_273567bd55378b53).

- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L932)

  Computes the CRC-16/CCITT-FALSE checksum of the data type signature in the little-endian byte order. This value is then used to seed the transfer CRC for UAVCAN v0 and DroneCAN transfers.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(data_type_signature := input_data_type_signature)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:655](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L655) · [canard.h:657](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_15f79afcd27ddaef).

- [`net\can\canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1137)

  --------------------------------- UAVCAN v0 & DroneCAN legacy compatibility API ---------------------------------

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_publish(self := input_self; deadline := input_deadline; iface_bitmap := input_iface_bitmap; priority := input_priority; data_type_id := input_data_type_id; crc_seed := input_crc_seed; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:550](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L550) · [canard.h:587](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_27e9f985243c6dff).

- [`net\can\canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1072)

  Enqueue a legacy v0 service request on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_request(self := input_self; deadline := input_deadline; priority := input_priority; data_type_id := input_data_type_id; crc_seed := input_crc_seed; server_node_id := input_server_node_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:597](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L597) · [canard.h:599](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_83b69a62541fde90).

- [`net\can\canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1045)

  Enqueue a legacy v0 service response on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_respond(self := input_self; deadline := input_deadline; priority := input_priority; data_type_id := input_data_type_id; crc_seed := input_crc_seed; client_node_id := input_client_node_id; transfer_id := input_transfer_id; payload := input_payload; user_context := input_user_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:609](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L609) · [canard.h:611](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_c407748969543ebf).

- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1332)

  Register a legacy v0 message subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b(). Anonymous v0 messages carry only the 2 low data-type-ID bits, so only data_type_id in [0,3] can receive them.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_subscribe(self := input_self; subscription := input_subscription; data_type_id := input_data_type_id; crc_seed := input_crc_seed; extent := input_extent; transfer_id_timeout := input_transfer_id_timeout; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:621](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L621) · [canard.h:625](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e5d59546f2ec7acf).

- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1356)

  Register a legacy v0 request subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_request(self := input_self; subscription := input_subscription; data_type_id := input_data_type_id; crc_seed := input_crc_seed; extent := input_extent; transfer_id_timeout := input_transfer_id_timeout; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:633](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L633) · [canard.h:636](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_73faa8fb783953bc).

- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1182)

  Register a legacy v0 response subscription. Response transfers necessarily have a zero transfer-ID timeout. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_response(self := input_self; subscription := input_subscription; data_type_id := input_data_type_id; crc_seed := input_crc_seed; extent := input_extent; vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:644](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L644) · [canard.h:648](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_842d7fafd0c42c74).

<a id="example-capi_15f79afcd27ddaef"></a>
#### Шаблон вызова: `net\can\canard_v0_crc_seed_from_data_type_signature`

Вычисление начального CRC v0 для нулевой 64-битной сигнатуры типа.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_control_extra_libcanard_readonly_uint64_t_1e4a96f315: data_type_signature
        return: c.uint16_t
        run:
            return: net\can\canard_v0_crc_seed_from_data_type_signature(data_type_signature := data_type_signature)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data_type_signature` | `0` — Unsigned 64-bit data-type signature. |

Проверка ожидает нативный результат: `12606`.

[Пример LMX](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`kind` — вид передачи Canard; результат сообщает соответствующую ему версию протокола.

- [`net\can\canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L909)

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_kind_version(kind := input_kind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:107](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_0429dec83766e5b5).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `vtable`, `memory` | Self — инициализируемый объект; vtable задаёт callbacks Canard, memory — интерфейсы выделения и освобождения памяти. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap выбирает интерфейсы; tx_queue_capacity задаёт ёмкость очереди передачи, filter_count — число аппаратных фильтров, доступных для настройки. |
| `prng_seed` | Начальное состояние внутреннего генератора псевдослучайных чисел. |

- [`net\can\canard_new`](../../docs/core_catalog/bindings/net.lm2#L1109)

  The TX queue is shared between all redundant interfaces with deduplication (each frame is enqueued only once). The capacity set here is therefore the total capacity across all interfaces.

  **Форма вызова:**

  ```lm2
  net\can\libcanard\canard_new(self := input_self; vtable := input_vtable; memory := input_memory; iface_bitmap := input_iface_bitmap; tx_queue_capacity := input_tx_queue_capacity; prng_seed := input_prng_seed; filter_count := input_filter_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [canard.h:363](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L363) · [canard.h:391](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_076a70152a96d111).

[Все группы операторов](../operators.ru.md)
