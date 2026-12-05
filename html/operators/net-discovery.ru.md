# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

Группа: `net\discovery`.

Обнаружение сервисов использует DNS-записи в локальном обмене. Приложение формирует запрос или объявление, отправляет его через сокет и разбирает найденные записи; имя сервиса, адрес и порт задают разные части результата.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| mdns | [Справка](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/network_extra_mdns.lm3) | Поиск служб в локальной сети и обработка пакетов Multicast DNS. |

## Содержание

- [Записи и пакеты](#purpose-records)
- [Соединения, события и параметры](#purpose-events)

<a id="purpose-records"></a>
## Записи и пакеты

Пакет содержит DNS-записи определённых типов; чтение и запись сохраняют их поля и длины.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\discovery\mdns_answer_add_question_unicast`
- `net\discovery\mdns_answer_add_record`
- `net\discovery\mdns_answer_add_record_header`
- `net\discovery\mdns_answer_add_txt_record`
- `net\discovery\mdns_answer_multicast_rclass_ttl`
- `net\discovery\mdns_multiquery_send`
- `net\discovery\mdns_query_answer_multicast`
- `net\discovery\mdns_query_answer_unicast`
- `net\discovery\mdns_query_recv`
- `net\discovery\mdns_query_send`
- `net\discovery\mdns_record_parse_a`
- `net\discovery\mdns_record_parse_aaaa`
- `net\discovery\mdns_record_parse_ptr`
- `net\discovery\mdns_record_parse_srv`
- `net\discovery\mdns_record_parse_txt`
- `net\discovery\mdns_record_update_rclass_ttl`
- `net\discovery\mdns_records_parse`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\discovery\mdns_answer_get_record_count`

<a id="purpose-events"></a>
## Соединения, события и параметры

Сокет и цикл событий обеспечивают доставку запросов и обнаруженных записей.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `net\discovery\mdns_announce_multicast`
- `net\discovery\mdns_discovery_recv`
- `net\discovery\mdns_discovery_send`
- `net\discovery\mdns_goodbye_multicast`
- `net\discovery\mdns_htonl`
- `net\discovery\mdns_htons`
- `net\discovery\mdns_multicast_send`
- `net\discovery\mdns_ntohl`
- `net\discovery\mdns_ntohs`
- `net\discovery\mdns_socket_listen`
- `net\discovery\mdns_socket_open_ipv4`
- `net\discovery\mdns_socket_open_ipv6`
- `net\discovery\mdns_string_equal`
- `net\discovery\mdns_string_extract`
- `net\discovery\mdns_string_find`
- `net\discovery\mdns_string_make`
- `net\discovery\mdns_string_make_ref`
- `net\discovery\mdns_string_skip`
- `net\discovery\mdns_string_table_add`
- `net\discovery\mdns_string_table_find`
- `net\discovery\mdns_unicast_send`

<a id="example-capi_37a84d2fbf02d1ca"></a>
#### Пример: `net\discovery\mdns_ntohs`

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

[Пример на LMX](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/network_extra_mdns.help.lmx#L61)


### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `net\discovery\mdns_get_next_substring`
- `net\discovery\mdns_is_string_ref`

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `net\discovery\mdns_socket_close`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `net\discovery\mdns_socket_setup_ipv4`
- `net\discovery\mdns_socket_setup_ipv6`

[Все группы операторов](../operators.ru.md)
