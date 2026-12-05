# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

Группа: `net\discovery`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| mdns | [Справка](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_mdns.lm3) | [Каталог](../../docs/core_catalog/catalog/network_extra_mdns.lmx) |

## Содержание

- [Записи и пакеты](#purpose-records)
- [Соединения, события и параметры](#purpose-events)

<a id="purpose-records"></a>
## Записи и пакеты

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L53)
- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L54)
- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L55)
- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L56)
- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L57)
- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L58)
- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L67)
- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L70)
- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L71)
- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L72)
- [`net\discovery\mdns_query_send`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L73)
- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L75)
- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L76)
- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L77)
- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L78)
- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L79)
- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L80)
- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L81)

<a id="purpose-events"></a>
## Соединения, события и параметры

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L52)
- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L59)
- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L60)
- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L61)
- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L62)
- [`net\discovery\mdns_htonl`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L63)
- [`net\discovery\mdns_htons`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L64)
- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L65)
- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L66)
- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L68)
- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L69)
- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L82)
- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L83)
- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L84)
- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L85)
- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L86)
- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L87)
- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L88)
- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L89)
- [`net\discovery\mdns_string_find`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L90)
- [`net\discovery\mdns_string_make`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L91)
- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L92)
- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L93)
- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L94)
- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L95)
- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/catalog/network_extra_mdns.lmx#L96)

<a id="example-capi_37a84d2fbf02d1ca"></a>
### Пример: `net\discovery\mdns_ntohs`

Чтение DNS-байтов 0x12, 0x34 как целого 4660.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_mdns\capi_37a84d2fbf02d1ca(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_data` | Допустимая доступная для чтения двухбайтовая область со значениями 18 и 52 в этом порядке. Выравнивание указателя по `uint16_t` не требуется. |

Условия примера:

- Входная область остаётся доступной для чтения на время вызова; функция не сохраняет и не изменяет её.

В проверке примера ожидается: `4660`.

[Пример и проверка результата](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx)

[Все группы операторов](../operators.ru.md)
