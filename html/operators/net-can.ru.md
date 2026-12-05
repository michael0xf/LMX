# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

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

- `net\can\canard_ingest_frame`

<a id="purpose-filters"></a>
## Фильтры и адресация

Фильтр выбирает принимаемые идентификаторы; адресация связывает кадры с узлами и видами сообщений.

- `net\can\canard_set_node_id`

<a id="purpose-connection"></a>
## Каналы и параметры

Параметры транспорта задают размеры, идентификаторы и рабочие ограничения канала.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\can\canard_destroy`

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\can\canard_find_subscription`
- `net\can\canard_pending_ifaces`
- `net\can\canard_poll`
- `net\can\canard_publish_13b`
- `net\can\canard_publish_16b`
- `net\can\canard_refcount_dec`
- `net\can\canard_refcount_inc`
- `net\can\canard_request`
- `net\can\canard_respond`
- `net\can\canard_subscribe_13b`
- `net\can\canard_subscribe_16b`
- `net\can\canard_subscribe_request`
- `net\can\canard_subscribe_response`
- `net\can\canard_unsubscribe`
- `net\can\canard_v0_crc_seed_from_data_type_signature`
- `net\can\canard_v0_publish`
- `net\can\canard_v0_request`
- `net\can\canard_v0_respond`
- `net\can\canard_v0_subscribe`
- `net\can\canard_v0_subscribe_request`
- `net\can\canard_v0_subscribe_response`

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

- `net\can\canard_kind_version`

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `net\can\canard_new`

[Все группы операторов](../operators.ru.md)
