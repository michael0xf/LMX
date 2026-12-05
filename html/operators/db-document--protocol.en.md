# Protocol and network streams

Protocol and network streams — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L915) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-protocol"></a>
## Protocol and network streams

A wire message contains a header and fields for its opcode. Streams and sockets transport its bytes; RPC helpers inspect and populate message fields rather than executing collection queries themselves.

### Message headers

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `data`, `length`, `data_end` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `op_code`, `message_length`, `request_id`, `response_to` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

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

### Protocol-operation fields

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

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

### Sockets and addresses

| Arguments | Meaning and use |
| --- | --- |
| `client`, `stream` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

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

### Byte streams and transfer configuration

| Arguments | Meaning and use |
| --- | --- |
| `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `host`, `fd`, `path` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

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
- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L2148) — Poll a set of streams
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

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
