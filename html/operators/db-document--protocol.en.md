# Protocol and network streams

Protocol and network streams — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-protocol"></a>
## Protocol and network streams

A wire message contains a header and fields for its opcode. Streams and sockets transport its bytes; RPC helpers inspect and populate message fields rather than executing collection queries themselves.

### Message headers

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `data`, `length`, `data_end` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `op_code`, `message_length`, `request_id`, `response_to` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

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

### Protocol-operation fields

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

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

### Sockets and addresses

| Arguments | Meaning and use |
| --- | --- |
| `client`, `stream` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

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

### Byte streams and transfer configuration

| Arguments | Meaning and use |
| --- | --- |
| `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `host`, `fd`, `path` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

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
- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25730) — Poll a set of streams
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

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
