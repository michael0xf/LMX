# Протокол и сетевые потоки

Протокол и сетевые потоки — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-protocol"></a>
## Протокол и сетевые потоки

Сетевое сообщение состоит из заголовка и полей выбранного opcode. Потоки и сокеты передают его байты; функции RPC читают и заполняют поля сообщения, а не выполняют запрос к коллекции сами по себе.

### Заголовок сообщения

- `db\document\mcd_rpc_header_get_message_length`
- `db\document\mcd_rpc_header_get_op_code`
- `db\document\mcd_rpc_header_get_request_id`
- `db\document\mcd_rpc_header_get_response_to`
- `db\document\mcd_rpc_header_set_message_length`
- `db\document\mcd_rpc_header_set_op_code`
- `db\document\mcd_rpc_header_set_request_id`
- `db\document\mcd_rpc_header_set_response_to`
- `db\document\mcd_rpc_message_destroy`
- `db\document\mcd_rpc_message_from_data`
- `db\document\mcd_rpc_message_from_data_in_place`
- `db\document\mcd_rpc_message_new`
- `db\document\mcd_rpc_message_reset`
- `db\document\mcd_rpc_message_set_length`
- `db\document\mcd_rpc_message_to_iovecs`

### Поля протокольных операций

- `db\document\mcd_rpc_op_compressed_get_compressed_message`
- `db\document\mcd_rpc_op_compressed_get_compressed_message_length`
- `db\document\mcd_rpc_op_compressed_get_compressor_id`
- `db\document\mcd_rpc_op_compressed_get_original_opcode`
- `db\document\mcd_rpc_op_compressed_get_uncompressed_size`
- `db\document\mcd_rpc_op_compressed_set_compressed_message`
- `db\document\mcd_rpc_op_compressed_set_compressor_id`
- `db\document\mcd_rpc_op_compressed_set_original_opcode`
- `db\document\mcd_rpc_op_compressed_set_uncompressed_size`
- `db\document\mcd_rpc_op_delete_get_flags`
- `db\document\mcd_rpc_op_delete_get_selector`
- `db\document\mcd_rpc_op_delete_set_flags`
- `db\document\mcd_rpc_op_delete_set_selector`
- `db\document\mcd_rpc_op_get_more_get_number_to_return`
- `db\document\mcd_rpc_op_get_more_set_number_to_return`
- `db\document\mcd_rpc_op_insert_get_documents`
- `db\document\mcd_rpc_op_insert_get_documents_len`
- `db\document\mcd_rpc_op_insert_get_flags`
- `db\document\mcd_rpc_op_insert_set_documents`
- `db\document\mcd_rpc_op_insert_set_flags`
- `db\document\mcd_rpc_op_msg_get_checksum`
- `db\document\mcd_rpc_op_msg_get_flag_bits`
- `db\document\mcd_rpc_op_msg_get_sections_count`
- `db\document\mcd_rpc_op_msg_section_get_body`
- `db\document\mcd_rpc_op_msg_section_get_document_sequence`
- `db\document\mcd_rpc_op_msg_section_get_document_sequence_length`
- `db\document\mcd_rpc_op_msg_section_get_identifier`
- `db\document\mcd_rpc_op_msg_section_get_kind`
- `db\document\mcd_rpc_op_msg_section_get_length`
- `db\document\mcd_rpc_op_msg_section_set_body`
- `db\document\mcd_rpc_op_msg_section_set_document_sequence`
- `db\document\mcd_rpc_op_msg_section_set_identifier`
- `db\document\mcd_rpc_op_msg_section_set_kind`
- `db\document\mcd_rpc_op_msg_section_set_length`
- `db\document\mcd_rpc_op_msg_set_checksum`
- `db\document\mcd_rpc_op_msg_set_flag_bits`
- `db\document\mcd_rpc_op_msg_set_sections_count`
- `db\document\mcd_rpc_op_reply_get_documents`
- `db\document\mcd_rpc_op_reply_get_documents_len`
- `db\document\mcd_rpc_op_reply_get_number_returned`
- `db\document\mcd_rpc_op_reply_get_response_flags`
- `db\document\mcd_rpc_op_reply_get_starting_from`
- `db\document\mcd_rpc_op_reply_set_documents`
- `db\document\mcd_rpc_op_reply_set_number_returned`
- `db\document\mcd_rpc_op_reply_set_response_flags`
- `db\document\mcd_rpc_op_reply_set_starting_from`
- `db\document\mcd_rpc_op_update_get_flags`
- `db\document\mcd_rpc_op_update_get_selector`
- `db\document\mcd_rpc_op_update_get_update`
- `db\document\mcd_rpc_op_update_set_flags`
- `db\document\mcd_rpc_op_update_set_selector`
- `db\document\mcd_rpc_op_update_set_update`

### Сокеты и адреса

- `db\document\mongoc_client_set_sockettimeoutms`
- `db\document\mongoc_socket_accept`
- `db\document\mongoc_socket_bind`
- `db\document\mongoc_socket_check_closed`
- `db\document\mongoc_socket_close`
- `db\document\mongoc_socket_connect`
- `db\document\mongoc_socket_destroy`
- `db\document\mongoc_socket_errno`
- `db\document\mongoc_socket_getnameinfo`
- `db\document\mongoc_socket_getsockname`
- `db\document\mongoc_socket_inet_ntop`
- `db\document\mongoc_socket_listen`
- `db\document\mongoc_socket_new`
- `db\document\mongoc_socket_poll`
- `db\document\mongoc_socket_recv`
- `db\document\mongoc_socket_send`
- `db\document\mongoc_socket_sendv`
- `db\document\mongoc_socket_setsockopt`
- `db\document\mongoc_stream_socket_get_socket`
- `db\document\mongoc_stream_socket_new`

### Потоки байтов и конфигурация обмена

- `db\document\mongoc_client_get_handshake_description`
- `db\document\mongoc_client_set_stream_initiator`
- `db\document\mongoc_handshake_data_append`
- `db\document\mongoc_stream_buffered_new`
- `db\document\mongoc_stream_check_closed`
- `db\document\mongoc_stream_close`
- `db\document\mongoc_stream_destroy`
- `db\document\mongoc_stream_failed`
- `db\document\mongoc_stream_file_get_fd`
- `db\document\mongoc_stream_file_new`
- `db\document\mongoc_stream_file_new_for_path`
- `db\document\mongoc_stream_flush`
- `db\document\mongoc_stream_get_base_stream`
- `db\document\mongoc_stream_get_tls_stream`
- `db\document\mongoc_stream_poll` — Опросить набор потоков.
- `db\document\mongoc_stream_read`
- `db\document\mongoc_stream_readv`
- `db\document\mongoc_stream_setsockopt`
- `db\document\mongoc_stream_should_retry`
- `db\document\mongoc_stream_timed_out`
- `db\document\mongoc_stream_tls_handshake`
- `db\document\mongoc_stream_tls_handshake_block`
- `db\document\mongoc_stream_tls_new_with_hostname`
- `db\document\mongoc_stream_tls_openssl_new`
- `db\document\mongoc_stream_tls_secure_channel_new`
- `db\document\mongoc_stream_tls_secure_transport_new`
- `db\document\mongoc_stream_write`
- `db\document\mongoc_stream_writev`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
