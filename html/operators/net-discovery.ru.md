# Обнаружение сетевых служб

Обнаружение сетевых служб — библиотека mdns.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `address`, `address_size`, `from`, `addrlen`, `addr` | Sock — сокет обмена. Address/address_size задают получателя unicast; from/addrlen — входной адрес отправителя при разборе пакета. Parse_a/aaaa записывает адрес в addr. |
| `buffer`, `data`, `size`, `capacity`, `offset`, `length`, `strbuffer` | Buffer содержит пакет; data у add_* указывает текущую позицию записи. Size/offset/length ограничивают входной участок в байтах. Strbuffer принимает разобранное имя; его capacity измеряется в байтах. |
| `records`, `record_count` | В add_txt records — входной массив записей, record_count — его число элементов. В parse_txt records — выходной массив, capacity — ёмкость в записях. В records_parse records задаёт число записей для разбора. |
| `record_type`, `type`, `name`, `name_length`, `record`, `rclass`, `ttl`, `query_id` | Имя, тип и class описывают вопрос или запись; длина имени задаётся в байтах, ttl — в секундах. Query_id связывает ответ с запросом. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `query`, `count` | Answer — основная запись ответа; authority/additional — дополнительные массивы с числом элементов. Multiquery получает массив query и число вопросов count. |
| `callback`, `user_data`, `string_table` | Callback получает разобранные записи и user_data. String_table хранит позиции уже записанных DNS-имён для сжатия ссылками. |

- [`net\discovery\mdns_answer_add_question_unicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L424)
- [`net\discovery\mdns_answer_add_record`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L442)
- [`net\discovery\mdns_answer_add_record_header`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L458)
- [`net\discovery\mdns_answer_add_txt_record`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L474)
- [`net\discovery\mdns_answer_multicast_rclass_ttl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L506)
- [`net\discovery\mdns_multiquery_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L640)
- [`net\discovery\mdns_query_answer_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L681)
- [`net\discovery\mdns_query_answer_unicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L700)
- [`net\discovery\mdns_query_recv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L725)
- [`net\discovery\mdns_query_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L742)
- [`net\discovery\mdns_record_parse_a`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L760)
- [`net\discovery\mdns_record_parse_aaaa`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L776)
- [`net\discovery\mdns_record_parse_ptr`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L792)
- [`net\discovery\mdns_record_parse_srv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L809)
- [`net\discovery\mdns_record_parse_txt`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L826)
- [`net\discovery\mdns_record_update_rclass_ttl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L843)
- [`net\discovery\mdns_records_parse`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L857)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`records` — массив записей ответа, `record_count` — число его элементов; результат сообщает число DNS records, которые формирует этот набор.

- [`net\discovery\mdns_answer_get_record_count`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L493)

<a id="purpose-events"></a>
## Соединения, события и параметры

Сокет и цикл событий обеспечивают доставку запросов и обнаруженных записей.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `sock`, `saddr`, `address`, `address_size` | Sock — сокет обмена; saddr задаёт локальный адрес при открытии, address/address_size — получателя unicast. |
| `buffer`, `capacity`, `size`, `data` | Send читает size байтов buffer; recv/listen заполняет буфер ёмкостью capacity байтов. В string_make data — текущая позиция выходного пакета. |
| `answer`, `authority`, `authority_count`, `additional`, `additional_count`, `callback`, `user_data` | Публикация получает основную запись и массивы authority/additional с количествами. При приёме callback вызывается для записей с переданным user_data. |
| `buffer_lhs`, `size_lhs`, `ofs_lhs`, `buffer_rhs`, `size_rhs`, `ofs_rhs`, `offset`, `str`, `length`, `name`, `c` | Разбор имён получает исходные пакеты/длины и обновляет указатели смещений. Extract пишет имя в str; find ищет символ c. Make читает name длиной length байтов. |
| `string_table`, `ref_offset`, `first_length`, `total_length` | String_table хранит позиции DNS-имён; ref_offset задаёт ссылку в пакете. First_length и total_length описывают первую метку и оставшееся имя в байтах. |
| `val` | Htons/htonl записывает val в сетевом порядке в data; ntohs/ntohl читает число из data. |

- [`net\discovery\mdns_announce_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L405)
- [`net\discovery\mdns_discovery_recv`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L527)
- [`net\discovery\mdns_discovery_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L543)
- [`net\discovery\mdns_goodbye_multicast`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L569)
- [`net\discovery\mdns_htonl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L588)
- [`net\discovery\mdns_htons`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L601)
- [`net\discovery\mdns_multicast_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L626)
- [`net\discovery\mdns_ntohl`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L657)
- [`net\discovery\mdns_ntohs`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L669)
- [`net\discovery\mdns_socket_listen`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L891)
- [`net\discovery\mdns_socket_open_ipv4`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L907)
- [`net\discovery\mdns_socket_open_ipv6`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L919)
- [`net\discovery\mdns_string_equal`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L957)
- [`net\discovery\mdns_string_extract`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L974)
- [`net\discovery\mdns_string_find`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L990)
- [`net\discovery\mdns_string_make`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1005)
- [`net\discovery\mdns_string_make_ref`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1022)
- [`net\discovery\mdns_string_skip`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1036)
- [`net\discovery\mdns_string_table_add`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1050)
- [`net\discovery\mdns_string_table_find`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1063)
- [`net\discovery\mdns_unicast_send`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L1080)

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

| Аргументы | Назначение и применение |
| --- | --- |
| `rawdata`, `size`, `offset` | Исходный DNS-пакет, его размер и байтовое смещение следующей метки имени. |
| `val` | Байт длины/типа метки: is_string_ref проверяет признак сжатой ссылки. |

- [`net\discovery\mdns_get_next_substring`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L555)
- [`net\discovery\mdns_is_string_ref`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L614)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`sock` — mDNS socket, который требуется закрыть.

- [`net\discovery\mdns_socket_close`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L879)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

`sock` — открытый socket; `saddr` задаёт локальный IPv4/IPv6 address для настройки mDNS multicast.

- [`net\discovery\mdns_socket_setup_ipv4`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L931)
- [`net\discovery\mdns_socket_setup_ipv6`](../../docs/core_catalog/bindings/network_extra_mdns.lm3#L944)

[Все группы операторов](../operators.ru.md)
