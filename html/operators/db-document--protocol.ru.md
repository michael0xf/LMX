# Протокол и сетевые потоки

Протокол и сетевые потоки — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L915) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-protocol"></a>
## Протокол и сетевые потоки

Сетевое сообщение состоит из заголовка и полей выбранного opcode. Потоки и сокеты передают его байты; функции RPC читают и заполняют поля сообщения, а не выполняют запрос к коллекции сами по себе.

### Заголовок сообщения

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `data`, `length`, `data_end` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `op_code`, `message_length`, `request_id`, `response_to` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L7085)
- [`db\document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L7090)
- [`db\document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L7095)
- [`db\document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L7100)
- [`db\document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L1511)
- [`db\document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L1560)
- [`db\document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L1582)
- [`db\document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L1604)
- [`db\document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L7105)
- [`db\document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L2325)
- [`db\document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L2938)
- [`db\document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L3224)
- [`db\document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L7110)
- [`db\document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L1637)
- [`db\document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L7301)

### Поля протокольных операций

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Байты сообщения или BSON-последовательности с явной длиной/границей. Компрессированный payload хранится отдельно от размера исходного сообщения. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |

- [`db\document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L7115)
- [`db\document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L7120)
- [`db\document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L7125)
- [`db\document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L7130)
- [`db\document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L7135)
- [`db\document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L2572)
- [`db\document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L3197)
- [`db\document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L1571)
- [`db\document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L1626)
- [`db\document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L7140)
- [`db\document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L7150)
- [`db\document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L1485)
- [`db\document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L7365)
- [`db\document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L7165)
- [`db\document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L1533)
- [`db\document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L7170)
- [`db\document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L7175)
- [`db\document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L7180)
- [`db\document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2584)
- [`db\document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L1490)
- [`db\document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L7200)
- [`db\document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L7205)
- [`db\document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L7210)
- [`db\document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L2064)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2069)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L2074)
- [`db\document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L2079)
- [`db\document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L2084)
- [`db\document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L2089)
- [`db\document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L2337)
- [`db\document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L2195)
- [`db\document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L2349)
- [`db\document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L2374)
- [`db\document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L2124)
- [`db\document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L3101)
- [`db\document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L3112)
- [`db\document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L2100)
- [`db\document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L7250)
- [`db\document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L7255)
- [`db\document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L7260)
- [`db\document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L7265)
- [`db\document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L7270)
- [`db\document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L2589)
- [`db\document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L1522)
- [`db\document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L1593)
- [`db\document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L1615)
- [`db\document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L7275)
- [`db\document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L7285)
- [`db\document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L7290)
- [`db\document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L1500)
- [`db\document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L7370)
- [`db\document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L7381)

### Сокеты и адреса

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `stream` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L1342)
- [`db\document\mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L1758)
- [`db\document\mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L2601)
- [`db\document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L7930)
- [`db\document\mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L7967)
- [`db\document\mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L2642)
- [`db\document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L7935)
- [`db\document\mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L7940)
- [`db\document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L7945)
- [`db\document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L7957)
- [`db\document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L2560)
- [`db\document\mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L3209)
- [`db\document\mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L966)
- [`db\document\mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L2136)
- [`db\document\mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L2953)
- [`db\document\mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L2655)
- [`db\document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L2668)
- [`db\document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L1835)
- [`db\document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L8073)
- [`db\document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L7972)

### Потоки байтов и конфигурация обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `flags` | Поля заголовка и секций RPC: тип операции, длина, идентификаторы запроса/ответа, флаги и индекс нужной секции. |
| `host`, `fd`, `path` | Сокет или адрес назначения. addrlen описывает размер структуры адреса; domain/type/protocol выбирают семейство и вид сокета. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | Буфер/массив буферов, объём передачи и срок ожидания. Имена с msec/ms задают миллисекунды; expire_at — абсолютный срок по контракту сокетного API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Уровень и имя настройки сокета, значение и его размер; initiator создаёт поток с переданным user_data, events выбирает ожидаемые события. |

- [`db\document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L3137)
- [`db\document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L1945)
- [`db\document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/db.lm2#L5475)
- [`db\document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/db.lm2#L1998)
- [`db\document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L8028)
- [`db\document\mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L8033)
- [`db\document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L8038)
- [`db\document\mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L8043)
- [`db\document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L8048)
- [`db\document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L976)
- [`db\document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L1820)
- [`db\document\mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L8053)
- [`db\document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L8058)
- [`db\document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L8063)
- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L2148) — Опросить набор потоков.
- [`db\document\mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L2897)
- [`db\document\mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L2911)
- [`db\document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L1849)
- [`db\document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L8068)
- [`db\document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L8078)
- [`db\document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L2474)
- [`db\document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L2488)
- [`db\document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L2720)
- [`db\document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/db.lm2#L2725)
- [`db\document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/db.lm2#L2730)
- [`db\document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/db.lm2#L2735)
- [`db\document\mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L2615)
- [`db\document\mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L2628)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
