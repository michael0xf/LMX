# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\can`.

CAN передаёт короткие кадры с идентификаторами. Сначала настраивают транспорт и адресацию, затем помещают исходящие данные в очередь и обрабатывают принятые кадры. Контрольная сумма и идентификатор типа связывают кадры с форматом сообщения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcanard | [Справка](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_libcanard.lm3) | Транспорт Cyphal/CAN и версионированные типы данных с явными подписками, временем жизни передач и аллокаторами. |

## Содержание

- [Кадры и передача](#purpose-frames)
- [Фильтры и адресация](#purpose-filters)
- [Каналы и параметры](#purpose-connection)

<a id="purpose-frames"></a>
## Кадры и передача

Кадры поступают в очередь отправки или обработку приёма с идентификатором и полезными байтами.

`self` — Canard instance. `timestamp` — монотонное время приёма в микросекундах; `iface_index` выбирает интерфейс. `extended_can_id` содержит 29-битный CAN ID, `can_data` — payload кадра.

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L269)

<a id="purpose-filters"></a>
## Фильтры и адресация

Фильтр выбирает принимаемые идентификаторы; адресация связывает кадры с узлами и видами сообщений.

`self` выбирает Canard instance; `node_id` задаёт локальный node ID по правилам используемой версии протокола.

- [`net\can\canard_set_node_id`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L441)

<a id="purpose-connection"></a>
## Каналы и параметры

Параметры транспорта задают размеры, идентификаторы и рабочие ограничения канала.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`self` — Canard instance, ресурсы которого освобождаются через установленный memory interface.

- [`net\can\canard_destroy`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L243)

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

- [`net\can\canard_find_subscription`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L255)
- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L315)
- [`net\can\canard_poll`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L327)
- [`net\can\canard_publish_13b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L340)
- [`net\can\canard_publish_16b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L359)
- [`net\can\canard_refcount_dec`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L378)
- [`net\can\canard_refcount_inc`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L391)
- [`net\can\canard_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L403)
- [`net\can\canard_respond`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L422)
- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L454)
- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L471)
- [`net\can\canard_subscribe_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L488)
- [`net\can\canard_subscribe_response`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L505)
- [`net\can\canard_unsubscribe`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L521)
- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L534)
- [`net\can\canard_v0_publish`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L546)
- [`net\can\canard_v0_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L566)
- [`net\can\canard_v0_respond`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L586)
- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L606)
- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L624)
- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L642)

<a id="example-capi_15f79afcd27ddaef"></a>
#### Пример: `net\can\canard_v0_crc_seed_from_data_type_signature`

Вычисление начального CRC v0 для нулевой 64-битной сигнатуры типа.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_libcanard\capi_15f79afcd27ddaef(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data_type_signature` | `0` — Беззнаковая 64-битная сигнатура типа данных. |

В проверке примера ожидается: `12606`.

[Пример на LMX](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx#L61)


### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`kind` — вид передачи Canard; результат сообщает соответствующую ему версию протокола.

- [`net\can\canard_kind_version`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L285)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `self`, `vtable`, `memory` | Self — инициализируемый объект; vtable задаёт callbacks Canard, memory — интерфейсы выделения и освобождения памяти. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap выбирает интерфейсы; tx_queue_capacity задаёт ёмкость очереди передачи, filter_count — число аппаратных фильтров, доступных для настройки. |
| `prng_seed` | Начальное состояние внутреннего генератора псевдослучайных чисел. |

- [`net\can\canard_new`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L297)

[Все группы операторов](../operators.ru.md)
