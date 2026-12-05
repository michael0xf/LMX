# Протокол и сетевые потоки

Протокол и сетевые потоки — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-protocol"></a>
## Протокол и сетевые потоки

Сетевое сообщение состоит из заголовка и полей выбранного opcode. Потоки и сокеты передают его байты; функции RPC читают и заполняют поля сообщения, а не выполняют запрос к коллекции сами по себе.

### Заголовок сообщения

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `data`, `length`, `data_end` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `op_code`, `message_length`, `request_id`, `response_to` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16245)
- [`db\document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16257)
- [`db\document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16269)
- [`db\document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16281)
- [`db\document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16293)
- [`db\document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16306)
- [`db\document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16319)
- [`db\document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16332)
- [`db\document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16345)
- [`db\document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16357)
- [`db\document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16371)
- [`db\document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16386)
- [`db\document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16397)
- [`db\document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16409)
- [`db\document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16422)

### Поля протокольных операций

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16435)
- [`db\document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16447)
- [`db\document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16459)
- [`db\document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16471)
- [`db\document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16483)
- [`db\document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16495)
- [`db\document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16509)
- [`db\document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16522)
- [`db\document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16535)
- [`db\document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16548)
- [`db\document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16572)
- [`db\document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16584)
- [`db\document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16610)
- [`db\document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16647)
- [`db\document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16685)
- [`db\document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16698)
- [`db\document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16710)
- [`db\document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16722)
- [`db\document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16746)
- [`db\document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16760)
- [`db\document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16824)
- [`db\document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16836)
- [`db\document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16848)
- [`db\document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16860)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16873)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16886)
- [`db\document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16899)
- [`db\document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16912)
- [`db\document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16925)
- [`db\document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16938)
- [`db\document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16952)
- [`db\document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16967)
- [`db\document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16981)
- [`db\document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16995)
- [`db\document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17009)
- [`db\document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17022)
- [`db\document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17035)
- [`db\document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17210)
- [`db\document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17222)
- [`db\document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17234)
- [`db\document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17246)
- [`db\document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17258)
- [`db\document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17283)
- [`db\document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17297)
- [`db\document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17310)
- [`db\document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17323)
- [`db\document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17336)
- [`db\document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17360)
- [`db\document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17372)
- [`db\document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17384)
- [`db\document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17410)
- [`db\document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17423)

### Сокеты и адреса

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `stream` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22021)
- [`db\document\mongoc_socket_accept`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25339)
- [`db\document\mongoc_socket_bind`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25352)
- [`db\document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25366)
- [`db\document\mongoc_socket_close`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25378)
- [`db\document\mongoc_socket_connect`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25390)
- [`db\document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25405)
- [`db\document\mongoc_socket_errno`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25417)
- [`db\document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25429)
- [`db\document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25441)
- [`db\document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25455)
- [`db\document\mongoc_socket_listen`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25469)
- [`db\document\mongoc_socket_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25482)
- [`db\document\mongoc_socket_poll`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25496)
- [`db\document\mongoc_socket_recv`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25510)
- [`db\document\mongoc_socket_send`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25526)
- [`db\document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25541)
- [`db\document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25556)
- [`db\document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25804)
- [`db\document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25816)

### Потоки байтов и конфигурация обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `host`, `fd`, `path` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21294)
- [`db\document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22047)
- [`db\document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24277)
- [`db\document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25583)
- [`db\document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25596)
- [`db\document\mongoc_stream_close`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25608)
- [`db\document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25620)
- [`db\document\mongoc_stream_failed`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25632)
- [`db\document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25644)
- [`db\document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25656)
- [`db\document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25668)
- [`db\document\mongoc_stream_flush`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25682)
- [`db\document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25694)
- [`db\document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25706)
- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25730) — Опросить набор потоков.
- [`db\document\mongoc_stream_read`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25744)
- [`db\document\mongoc_stream_readv`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25760)
- [`db\document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25776)
- [`db\document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25792)
- [`db\document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25828)
- [`db\document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25840)
- [`db\document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25856)
- [`db\document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25871)
- [`db\document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25886)
- [`db\document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25901)
- [`db\document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25916)
- [`db\document\mongoc_stream_write`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25931)
- [`db\document\mongoc_stream_writev`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25946)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
