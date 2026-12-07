# control_extra:libcanard — справка по методам

Закреплённая версия исходников: `5.0.0`. Лицензия: MIT AND CC0-1.0 (встроенный алгоритм splitmix64).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_6517eaa0e95eb228"></a>
## `canard_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |

```c
void canard_destroy ( canard_t * const self )
```

Приложение должно уничтожить все подписки, прежде чем вызывать это (это утверждается). Приложение также должно освободить все сохраненные представления frame TX, прежде чем вызывать это. queue TX будет очищена автоматически, если она не пуста.

**Native result:** `void`.

**Форма вызова [`canard_destroy`](../net.lm2#L887):**

```lm2
net\can\libcanard\canard_destroy(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:399](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L399) · [canard.h:402](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)


<a id="method-capi_73fbbec55f05cc4f"></a>
## `canard_find_subscription`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_readonly_canard_t_const_0d396a06e1` | — |
| `kind` | `c.lmx_control_extra_libcanard_readonly_canard_kind_t_db54b4b7a1` | — |
| `port_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |

```c
canard_subscription_t * canard_find_subscription ( const canard_t * const self , const canard_kind_t kind , const uint16_t port_id )
```

Возвращает установленную подписку, если она найдена, в противном случае NULL. Недопустимые значения типа также возвращают NULL. Сложность — это время регистрации в наборе подписок запрошенного типа.

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_find_subscription`](../net.lm2#L1372):**

```lm2
net\can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:540](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L540) · [canard.h:542](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)


<a id="method-capi_458b5233f44f5823"></a>
## `canard_ingest_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `timestamp` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `iface_index` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `extended_can_id` | `c.lmx_control_extra_libcanard_readonly_uint32_t_1bf8506097` | — |
| `can_data` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_t_41ae134ab4` | — |

```c
bool canard_ingest_frame ( canard_t * const self , const canard_us_t timestamp , const uint_least8_t iface_index , const uint32_t extended_can_id , const canard_bytes_t can_data )
```

True, если обработка прошла успешно, и false, если какой-либо из argument недействителен. О других сбоях сообщают счетчики. Эту function не следует вызывать из callback. callback подписки могут выполняться синхронно до возврата этой function. lifetime can_data может закончиться после возврата этой function. Доминирующими затратами в устойчивом состоянии являются поиск по подписке/сеансу во время регистрации; memory RX выделяется только тогда, когда требуется новое состояние, а владение payload нескольких frame передается через источник.

**Native result:** `bool`.

**Форма вызова [`canard_ingest_frame`](../net.lm2#L1159):**

```lm2
net\can\libcanard\canard_ingest_frame(input_self input_timestamp input_iface_index input_extended_can_id input_can_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:422](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L422) · [canard.h:429](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)


<a id="method-capi_0429dec83766e5b5"></a>
## `canard_kind_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kind` | `c.lmx_control_extra_libcanard_readonly_canard_kind_t_db54b4b7a1` | — |

```c
static inline uint_least8_t canard_kind_version ( const canard_kind_t kind )
```

**Native result:** `uint_least8_t`.

**Форма вызова [`canard_kind_version`](../net.lm2#L909):**

```lm2
net\can\libcanard\canard_kind_version(input_kind)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:107](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_076a70152a96d111"></a>
## `canard_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_vtable_t_const_ec5f78cca5` | — |
| `memory` | `c.lmx_control_extra_libcanard_readonly_canard_mem_set_t_f0af50971f` | — |
| `iface_bitmap` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `tx_queue_capacity` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `prng_seed` | `c.lmx_control_extra_libcanard_readonly_uint64_t_1e4a96f315` | — |
| `filter_count` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |

```c
bool canard_new ( canard_t * const self , const canard_vtable_t * const vtable , const canard_mem_set_t memory , const uint_least8_t iface_bitmap , const size_t tx_queue_capacity , const uint64_t prng_seed , const size_t filter_count )
```

queue TX совместно используется всеми резервными интерфейсами с дедупликацией (каждый frame ставится в queue только один раз). Таким образом, установленная здесь мощность представляет собой общую мощность всех интерфейсов.

Начальное число PRNG должно быть уникальным для каждого узла в сети; это может быть постоянное значение.
При отсутствии истинного RNG хороший способ получить начальное значение — использовать уникальный аппаратный идентификатор, хешированный до bit 64 с хорошим хэшем, например rapidhash.

Локальный узел ID будет выбран случайным образом по умолчанию, и stack будет контролировать сеть на предмет занятости узла ID.
и коллизии, и автоматически перейдет на свободный узел ID, если коллизия будет обнаружена.
Если требуется ручное распределение, используйте соответствующую function для установки узла ID после инициализации.

Счетчик фильтров — это количество приемных фильтров, которые может использовать stack. Можно передать нулевые фильтры, если фильтрация не нужна/не поддерживается. Когда количество активных подписок превышает количество
доступные фильтры, осуществляется объединение фильтров, которое, однако, имеет высокую сложность; поэтому рекомендуется, чтобы количество фильтров было либо достаточно большим, чтобы вместить все подписки, либо достаточно небольшим, состоящим из однозначных чисел, когда нагрузка объединения остается низкой. Конфигурация фильтра пересчитывается и применяется при каждом poll() после изменения набора подписок или локального узла ID.

Использование heap в устойчивом состоянии составляет O (передачи TX в очереди + frame TX в очереди + активные сеансы RX + слоты RX).
Каждый слот RX ограничен экстентом подписки; перерасчет фильтра может доминировать только в том случае, если необходимо слияние.

режим CAN FD выбран по умолчанию для исходящих frame; переопределите flag fd, чтобы изменить режим, если это необходимо.

iface_bitmap — набор интерфейсов, доступных на этом узле; к каждому interface bitmap при постановке в очередь применяется побитовое AND с iface_bitmap,
поэтому передача, предназначенная только для недоступных интерфейсов, нигде не ставится в очередь. Ноль делает узел доступным только для прослушивания (без TX).
Он может использовать только младшие bit CANARD_IFACE_COUNT.

Возвращает true в случае успеха и false, если какой-либо из parameter недействителен.

**Native result:** `bool`.

**Форма вызова [`canard_new`](../net.lm2#L1109):**

```lm2
net\can\libcanard\canard_new(input_self input_vtable input_memory input_iface_bitmap input_tx_queue_capacity input_prng_seed input_filter_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:363](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L363) · [canard.h:391](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)


<a id="method-capi_f2b5fba630c4bf1f"></a>
## `canard_pending_ifaces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_readonly_canard_t_const_0d396a06e1` | — |

```c
uint_least8_t canard_pending_ifaces ( const canard_t * const self )
```

Возвращает растровое изображение интерфейсов, ожидающих передачи. Это полезно для мультиплексирования IO.

**Native result:** `uint_least8_t`.

**Форма вызова [`canard_pending_ifaces`](../net.lm2#L920):**

```lm2
net\can\libcanard\canard_pending_ifaces(input_self)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:419](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L419) · [canard.h:420](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)


<a id="method-capi_0fa886432a59bebe"></a>
## `canard_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `tx_ready_iface_bitmap` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |

```c
void canard_poll ( canard_t * const self , const uint_least8_t tx_ready_iface_bitmap )
```

Это необходимо периодически вызывать, чтобы обеспечить живость. function должна вызываться как можно скорее, как только любой из интерфейсов, для которых имеются ожидающие исходящие передачи, станет доступным для записи, и не реже, чем раз в несколько миллисекунд. Частота вызовов определяет разрешение обработки крайнего срока. Работа пропорциональна истекшей/ожидающей работе TX; грязные фильтры RX могут привести к увеличению единовременной платы в зависимости от подписки. Здесь также предпринимаются попытки отложенной реконфигурации аппаратного фильтра.

**Native result:** `void`.

**Форма вызова [`canard_poll`](../net.lm2#L1307):**

```lm2
net\can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:411](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L411) · [canard.h:417](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)


<a id="method-capi_8a00fee45bf17b3d"></a>
## `canard_publish_13b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `iface_bitmap` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `subject_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_publish_13b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Форма вызова [`canard_publish_13b`](../net.lm2#L1206):**

```lm2
net\can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:465](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e58831eb81f471a7"></a>
## `canard_publish_16b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `iface_bitmap` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `subject_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_publish_16b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Поставьте в очередь передачу сообщений на указанных интерфейсах. Используйте CANARD_IFACE_BITMAP_ALL для отправки на все интерфейсы. Bitmap объединяется побитовой операцией AND с доступными интерфейсами узла, установленными в init; передача, нацеленная на отсутствие доступного интерфейса, нигде не ставится в очередь, и возвращается false. Порядок сообщений, наблюдаемый на шине, гарантируется для каждого субъекта до тех пор, пока приоритет более поздних сообщений не выше (в численном отношении не ниже), чем у более ранних сообщений. context передается в function vtable tx().

Стоимость примерно линейна в зависимости от количества отправленных frame банки плюс индексация queue во время регистрации.
Использование memory составляет один object передачи TX плюс один общий object frame TX на каждый выпущенный frame банки.

Возвращает true в случае успеха; false при недопустимых argument, исчерпании queue OOM, TX  или отсутствии доступного интерфейса.
См. err.oom и err.tx_capacity для OOM/сбоев емкости; падение, поскольку ни один запрошенный интерфейс не доступен, не увеличивает счетчик.

**Native result:** `bool`.

**Форма вызова [`canard_publish_16b`](../net.lm2#L1222):**

```lm2
net\can\libcanard\canard_publish_16b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:444](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L444) · [canard.h:457](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)


<a id="method-capi_e3ddba7cf40ddc84"></a>
## `canard_refcount_dec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `obj` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_t_41ae134ab4` | — |

```c
void canard_refcount_dec ( canard_t * const self , const canard_bytes_t obj )
```

Выпустите frame TX, сохраненный ранее. self должен владеть базовым ресурсом tx_frame. Это не применимо к представлениям payload RX.

**Native result:** `void`.

**Форма вызова [`canard_refcount_dec`](../net.lm2#L1017):**

```lm2
net\can\libcanard\canard_refcount_dec(input_self input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:440](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L440) · [canard.h:442](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)


<a id="method-capi_e575c723ba17d47c"></a>
## `canard_refcount_inc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_t_41ae134ab4` | — |

```c
void canard_refcount_inc ( const canard_bytes_t obj )
```

Сохраните представление frame TX, полученное из tx(), чтобы оно могло пережить callback и запись в queue TX. Сохраненное представление должно быть освобождено до вызова canard_destroy() на instance-владельце. Это не применимо к представлениям payload RX.

**Native result:** `void`.

**Форма вызова [`canard_refcount_inc`](../net.lm2#L899):**

```lm2
net\can\libcanard\canard_refcount_inc(input_obj)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:435](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L435) · [canard.h:438](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)


<a id="method-capi_f80451e2c334d396"></a>
## `canard_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `service_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `server_node_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Поставить запрос на обслуживание на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

**Native result:** `bool`.

**Форма вызова [`canard_request`](../net.lm2#L1004):**

```lm2
net\can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:474](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L474) · [canard.h:475](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)


<a id="method-capi_ad6fb6be0c2e7b5c"></a>
## `canard_respond`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `service_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `client_node_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Поставить в очередь ответ службы на всех ifaces; другая семантика, режимы сбоя и модель memory соответствуют canard_publish().

**Native result:** `bool`.

**Форма вызова [`canard_respond`](../net.lm2#L979):**

```lm2
net\can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:484](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L484) · [canard.h:485](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)


<a id="method-capi_746362f4d7058aec"></a>
## `canard_set_node_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `node_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |

```c
bool canard_set_node_id ( canard_t * const self , const uint_least8_t node_id )
```

Его можно вызвать после инициализации, чтобы вручную назначить нужный узел — ID. Это не отключает мониторинг занятости/столкновений; назначенный ID будет изменен, если будет обнаружено столкновение. Начатые многокадровые продолжения TX отменяются, а реконфигурация фильтра запланирована на следующий canard_poll(). Анонимный узел ID не разрешен. Ноль подходит только в том случае, если не требуется совместимость с устаревшим протоколом. Возвращает false, если какой-либо из argument недействителен.

**Native result:** `bool`.

**Форма вызова [`canard_set_node_id`](../net.lm2#L1294):**

```lm2
net\can\libcanard\canard_set_node_id(input_self input_node_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:404](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L404) · [canard.h:409](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)


<a id="method-capi_429562ab10d6ee24"></a>
## `canard_subscribe_13b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `subject_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `transfer_id_timeout` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_subscribe_13b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_subscribe_13b`](../net.lm2#L1265):**

```lm2
net\can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:510](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9818ddd012a577a6"></a>
## `canard_subscribe_16b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `subject_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `transfer_id_timeout` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_subscribe_16b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Зарегистрируйте новую подписку на тему с 13-bit или 16-bit ID. На каждую тему может быть не более одной подписки — ID под каждый размер ID; Идентификаторы разных размеров не конфликтуют. instance подписки нельзя перемещать во время использования.

Экстент определяет максимальный размер сообщения, которое может быть получено от субъекта; более длинные сообщения будут усекаться в соответствии с неявным правилом усечения (см. Спецификацию).
Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию.

Возвращает переданную подписку в случае успеха, действующую подписку, если уже существует подписка на тот же предмет, или NULL, если какой-либо из argument недействителен. Забивает пройденную подписку при сбое.

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_subscribe_16b`](../net.lm2#L1278):**

```lm2
net\can\libcanard\canard_subscribe_16b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:494](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L494) · [canard.h:504](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)


<a id="method-capi_33b0b9606b7943bd"></a>
## `canard_subscribe_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `service_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `transfer_id_timeout` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Одноадресные передачи в Cyphal/can v1.1 должны моделироваться как запросы к сервису-ID 511,  с array элементов 128 счетчиков передачи-ID, по одному на каждый удаленный компьютер. Для удовлетворения требований дедупликации требуется некоторый большой ненулевой timeout передачи-ID. Это выходит за рамки данной библиотеки, поэтому здесь не реализовано. Для каждой услуги может быть не более одной подписки по запросу — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_subscribe_request`](../net.lm2#L1246):**

```lm2
net\can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:517](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L517) · [canard.h:523](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)


<a id="method-capi_9b821bbc59d88c26"></a>
## `canard_subscribe_response`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `service_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

На каждую услугу может быть не более одной подписки на ответ — ID. Передачи ответов обязательно имеют нулевое timeout передачи — ID: https://github.com/OpenCyphal/libcanard/issues/247. Обновления подписки записываются во время журнала; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_subscribe_response`](../net.lm2#L953):**

```lm2
net\can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:530](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L530) · [canard.h:534](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)


<a id="method-capi_273567bd55378b53"></a>
## `canard_unsubscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |

```c
void canard_unsubscribe ( canard_t * const self , canard_subscription_t * const subscription )
```

Это можно использовать для отмены всех видов подписок, в т.ч. v0. Сложность зависит от времени регистрации в наборе подписок плюс линейно от количества принадлежащих ему удаленных сеансов.

**Native result:** `void`.

**Форма вызова [`canard_unsubscribe`](../net.lm2#L1085):**

```lm2
net\can\libcanard\canard_unsubscribe(input_self input_subscription)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:546](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L546) · [canard.h:548](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)


<a id="method-capi_15f79afcd27ddaef"></a>
## `canard_v0_crc_seed_from_data_type_signature`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data_type_signature` | `c.lmx_control_extra_libcanard_readonly_uint64_t_1e4a96f315` | — |

```c
uint16_t canard_v0_crc_seed_from_data_type_signature ( const uint64_t data_type_signature )
```

Вычисляет контрольную сумму CRC-16/CCITT-FALSE  signature datatype в byte order с прямым byte order. Это значение затем используется для заполнения передачи CRC для передач UAVCAN v0 и DroneCAN.

**Native result:** `uint16_t`.

**Форма вызова [`canard_v0_crc_seed_from_data_type_signature`](../net.lm2#L932):**

```lm2
net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:655](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L655) · [canard.h:657](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)


<a id="method-capi_27e9f985243c6dff"></a>
## `canard_v0_publish`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `iface_bitmap` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_v0_publish ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t data_type_id , const uint16_t crc_seed , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

--------------------------------- UAVCAN v0 и устаревшая совместимость DroneCAN API ---------------------------------

Внимание: из-за конструкции v0 проблема определения версии протокола для правильного анализа frame при многокадровой передаче неразрешима без наложения ограничений на конфигурацию сети.

Основная проблема заключается в том, что версия протокола закодирована в начальном состоянии bit переключения, который по определению можно наблюдать только в первом frame передачи; если есть одновременный мультикадр
передачи, отправленные одним и тем же узлом в рамках одной и той же передачи-ID в разных версиях, и их идентификаторы портов (а в случае передачи услуг также идентификаторы узла назначения со смещением bit 1) патологически совпадают с псевдонимами, удаленные абоненты будут рассматривать две последовательности frame как принадлежащие к одной и той же передаче.

Существуют различные эвристики, но из-за сложных краевых случаев не существует надежного решения для общего случая.
Рекомендуемое решение — принять хотя бы одно из следующих ограничений на конфигурацию сети:

- Один узел-ID может отправлять передачи только одной версии протокола. Проблема устранения неоднозначности решается тем фактом, что конечный автомат многокадровой повторной сборки обязательно индексирует состояния удаленного узла - ID (это не деталь реализации, а требование спецификации как UAVCAN v0, так и Cyphal/CAN).
Первый frame любой передачи принимается только в том случае, если версия протокола совпадает (в этом случае она надежно отслеживается); последующие frame, даже если они имеют псевдонимы, не приведут к повреждению данных, поскольку без начального frame передача не будет принята. Приложение может поддерживать более одного узла ID с несколькими canard_t.

- Один узел-ID может отправлять передачи обеих версий одновременно, если результирующие CAN IDs не являются псевдонимами.
Например, если v0 data type ID выбран так, что bit со значением 1 попадает на позицию зарезервированного bit со значением 0 в v1 CAN ID, неоднозначности не возникает.

Вышеупомянутое касается только передачи данных. Всегда безопасно получать передачи любой версии от любого узла, если соблюдаются вышеуказанные ограничения на эмиссию.

Устаревший протокол UAVCAN v0 имеет битовый приоритет 5, который получается из битового приоритета 3 путем сдвига влево.

Все устаревшие передачи всегда отправляются в режиме Classic CAN независимо от flag FD.

Чтобы получить начальное число CRC, используйте canard_v0_crc_seed_from_data_type_signature(); если payload не превышает 7 byte, начальное число CRC может быть произвольным, поскольку оно не требуется для передачи одного frame.
Interface bitmap объединяется побитовой операцией AND с доступными интерфейсами узла, установленными в init, как в canard_publish().
Возвращает true в случае успеха; false при недопустимых argument, исчерпании queue OOM, TX  или отсутствии доступного интерфейса.
Требуется ненулевой локальный узел ID.

**Native result:** `bool`.

**Форма вызова [`canard_v0_publish`](../net.lm2#L1137):**

```lm2
net\can\libcanard\canard_v0_publish(input_self input_deadline input_iface_bitmap input_priority input_data_type_id input_crc_seed input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:550](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L550) · [canard.h:587](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)


<a id="method-capi_83b69a62541fde90"></a>
## `canard_v0_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `server_node_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_v0_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Поставьте в очередь запрос на обслуживание устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

**Native result:** `bool`.

**Форма вызова [`canard_v0_request`](../net.lm2#L1072):**

```lm2
net\can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:597](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L597) · [canard.h:599](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)


<a id="method-capi_c407748969543ebf"></a>
## `canard_v0_respond`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `deadline` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `priority` | `c.lmx_control_extra_libcanard_readonly_canard_prio_t_5bc7e4f212` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `client_node_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `transfer_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `payload` | `c.lmx_control_extra_libcanard_readonly_canard_bytes_chain_t_222cb40f1f` | — |
| `user_context` | `c.lmx_control_extra_libcanard_void_const_e48d8ade70` | — |

```c
bool canard_v0_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Поставьте в очередь ответ службы устаревшей версии 0 на всех интерфейсах. Требуются ненулевой локальный узел ID и ненулевой целевой узел ID; другая семантика TX соответствует canard_v0_publish().

**Native result:** `bool`.

**Форма вызова [`canard_v0_respond`](../net.lm2#L1045):**

```lm2
net\can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:609](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L609) · [canard.h:611](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)


<a id="method-capi_e5d59546f2ec7acf"></a>
## `canard_v0_subscribe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `transfer_id_timeout` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_v0_subscribe ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Зарегистрируйте подписку на сообщения устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b(). Анонимные сообщения v0 содержат только младшие bit datatype 2 ID, поэтому их может принимать только data_type_id в [0,3] .

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_v0_subscribe`](../net.lm2#L1332):**

```lm2
net\can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:621](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L621) · [canard.h:625](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)


<a id="method-capi_73faa8fb783953bc"></a>
## `canard_v0_subscribe_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `transfer_id_timeout` | `c.lmx_control_extra_libcanard_readonly_canard_us_t_2d8a49ec78` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_v0_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Зарегистрируйте подписку на запрос устаревшей версии 0. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_v0_subscribe_request`](../net.lm2#L1356):**

```lm2
net\can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:633](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L633) · [canard.h:636](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)


<a id="method-capi_842d7fafd0c42c74"></a>
## `canard_v0_subscribe_response`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `self` | `c.lmx_control_extra_libcanard_canard_t_const_ba47eaac1e` | — |
| `subscription` | `c.lmx_control_extra_libcanard_canard_subscription_t_const_9003a9919e` | — |
| `data_type_id` | `c.lmx_control_extra_libcanard_readonly_uint_least8_t_2494955f49` | — |
| `crc_seed` | `c.lmx_control_extra_libcanard_readonly_uint16_t_65dd79a0c1` | — |
| `extent` | `c.lmx_control_extra_libcanard_readonly_size_t_b7f507d32c` | — |
| `vtable` | `c.lmx_control_extra_libcanard_readonly_canard_subscription_vtable_t_const_f70197ed75` | — |

```c
canard_subscription_t * canard_v0_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

Зарегистрируйте подписку на ответ устаревшей версии 0. Передачи ответов обязательно имеют нулевой timeout передачи — ID. Обновления подписки сохраняются в журнале; состояние каждого удаленного сеанса RX выделяется лениво по требованию. Семантика возврата соответствует canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Форма вызова [`canard_v0_subscribe_response`](../net.lm2#L1182):**

```lm2
net\can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [canard.h:644](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L644) · [canard.h:648](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)
