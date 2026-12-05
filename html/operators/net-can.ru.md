# Обмен данными по CAN

Обмен данными по CAN — библиотека libcanard.

[Все группы операторов](../operators.ru.md)

Группа: `net\can`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libcanard | [Справка](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/control_extra_libcanard.lm3) | [Каталог](../../docs/core_catalog/catalog/control_extra_libcanard.lmx) |

## Содержание

- [Кадры и передача](#purpose-frames)
- [Фильтры и адресация](#purpose-filters)
- [Каналы и параметры](#purpose-connection)

<a id="purpose-frames"></a>
## Кадры и передача

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L46)

<a id="purpose-filters"></a>
## Фильтры и адресация

- [`net\can\canard_set_node_id`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L57)

<a id="purpose-connection"></a>
## Каналы и параметры

- [`net\can\canard_destroy`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L44)
- [`net\can\canard_find_subscription`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L45)
- [`net\can\canard_kind_version`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L47)
- [`net\can\canard_new`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L48)
- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L49)
- [`net\can\canard_poll`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L50)
- [`net\can\canard_publish_13b`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L51)
- [`net\can\canard_publish_16b`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L52)
- [`net\can\canard_refcount_dec`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L53)
- [`net\can\canard_refcount_inc`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L54)
- [`net\can\canard_request`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L55)
- [`net\can\canard_respond`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L56)
- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L58)
- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L59)
- [`net\can\canard_subscribe_request`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L60)
- [`net\can\canard_subscribe_response`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L61)
- [`net\can\canard_unsubscribe`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L62)
- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L63)
- [`net\can\canard_v0_publish`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L64)
- [`net\can\canard_v0_request`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L65)
- [`net\can\canard_v0_respond`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L66)
- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L67)
- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L68)
- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/catalog/control_extra_libcanard.lmx#L69)

<a id="example-capi_15f79afcd27ddaef"></a>
### Пример: `net\can\canard_v0_crc_seed_from_data_type_signature`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx)

[Все группы операторов](../operators.ru.md)
