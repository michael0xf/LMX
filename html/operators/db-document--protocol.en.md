# Protocol and network streams

Protocol and network streams — the MongoDB C Driver library.

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\document`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MongoDB C Driver | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L1008) | BSON document construction plus MongoDB client APIs. |

<a id="purpose-protocol"></a>
## Protocol and network streams

A wire message contains a header and fields for its opcode. Streams and sockets transport its bytes; RPC helpers inspect and populate message fields rather than executing collection queries themselves.

### Message headers

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `data`, `length`, `data_end` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `op_code`, `message_length`, `request_id`, `response_to` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db\document\mcd_rpc_header_get_message_length`](../../docs/core_catalog/bindings/db.lm2#L18527)
- [`db\document\mcd_rpc_header_get_op_code`](../../docs/core_catalog/bindings/db.lm2#L18528)
- [`db\document\mcd_rpc_header_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L18529)
- [`db\document\mcd_rpc_header_get_response_to`](../../docs/core_catalog/bindings/db.lm2#L18530)
- [`db\document\mcd_rpc_header_set_message_length`](../../docs/core_catalog/bindings/db.lm2#L18531)
- [`db\document\mcd_rpc_header_set_op_code`](../../docs/core_catalog/bindings/db.lm2#L18532)
- [`db\document\mcd_rpc_header_set_request_id`](../../docs/core_catalog/bindings/db.lm2#L18533)
- [`db\document\mcd_rpc_header_set_response_to`](../../docs/core_catalog/bindings/db.lm2#L18534)
- [`db\document\mcd_rpc_message_destroy`](../../docs/core_catalog/bindings/db.lm2#L18535)
- [`db\document\mcd_rpc_message_from_data`](../../docs/core_catalog/bindings/db.lm2#L18536)
- [`db\document\mcd_rpc_message_from_data_in_place`](../../docs/core_catalog/bindings/db.lm2#L18537)
- [`db\document\mcd_rpc_message_new`](../../docs/core_catalog/bindings/db.lm2#L18538)
- [`db\document\mcd_rpc_message_reset`](../../docs/core_catalog/bindings/db.lm2#L18539)
- [`db\document\mcd_rpc_message_set_length`](../../docs/core_catalog/bindings/db.lm2#L18540)
- [`db\document\mcd_rpc_message_to_iovecs`](../../docs/core_catalog/bindings/db.lm2#L18541)

### Protocol-operation fields

| Arguments | Meaning and use |
| --- | --- |
| `rpc` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `documents`, `documents_len`, `length`, `body`, `document_sequence`, `document_sequence_length`, `compressed_message`, `compressed_message_length` | Message bytes or a BSON sequence with explicit length/boundary. A compressed payload is separate from the original message size. |
| `index`, `flags`, `flag_bits`, `kind`, `section_count`, `number_returned`, `starting_from`, `checksum` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |

- [`db\document\mcd_rpc_op_compressed_get_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L18542)
- [`db\document\mcd_rpc_op_compressed_get_compressed_message_length`](../../docs/core_catalog/bindings/db.lm2#L18543)
- [`db\document\mcd_rpc_op_compressed_get_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L18544)
- [`db\document\mcd_rpc_op_compressed_get_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L18545)
- [`db\document\mcd_rpc_op_compressed_get_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L18546)
- [`db\document\mcd_rpc_op_compressed_set_compressed_message`](../../docs/core_catalog/bindings/db.lm2#L18547)
- [`db\document\mcd_rpc_op_compressed_set_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L18548)
- [`db\document\mcd_rpc_op_compressed_set_original_opcode`](../../docs/core_catalog/bindings/db.lm2#L18549)
- [`db\document\mcd_rpc_op_compressed_set_uncompressed_size`](../../docs/core_catalog/bindings/db.lm2#L18550)
- [`db\document\mcd_rpc_op_delete_get_flags`](../../docs/core_catalog/bindings/db.lm2#L18551)
- [`db\document\mcd_rpc_op_delete_get_selector`](../../docs/core_catalog/bindings/db.lm2#L18553)
- [`db\document\mcd_rpc_op_delete_set_flags`](../../docs/core_catalog/bindings/db.lm2#L18554)
- [`db\document\mcd_rpc_op_delete_set_selector`](../../docs/core_catalog/bindings/db.lm2#L18556)
- [`db\document\mcd_rpc_op_get_more_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L18559)
- [`db\document\mcd_rpc_op_get_more_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L18562)
- [`db\document\mcd_rpc_op_insert_get_documents`](../../docs/core_catalog/bindings/db.lm2#L18563)
- [`db\document\mcd_rpc_op_insert_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L18564)
- [`db\document\mcd_rpc_op_insert_get_flags`](../../docs/core_catalog/bindings/db.lm2#L18565)
- [`db\document\mcd_rpc_op_insert_set_documents`](../../docs/core_catalog/bindings/db.lm2#L18567)
- [`db\document\mcd_rpc_op_insert_set_flags`](../../docs/core_catalog/bindings/db.lm2#L18568)
- [`db\document\mcd_rpc_op_msg_get_checksum`](../../docs/core_catalog/bindings/db.lm2#L18573)
- [`db\document\mcd_rpc_op_msg_get_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L18574)
- [`db\document\mcd_rpc_op_msg_get_sections_count`](../../docs/core_catalog/bindings/db.lm2#L18575)
- [`db\document\mcd_rpc_op_msg_section_get_body`](../../docs/core_catalog/bindings/db.lm2#L18576)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L18577)
- [`db\document\mcd_rpc_op_msg_section_get_document_sequence_length`](../../docs/core_catalog/bindings/db.lm2#L18578)
- [`db\document\mcd_rpc_op_msg_section_get_identifier`](../../docs/core_catalog/bindings/db.lm2#L18579)
- [`db\document\mcd_rpc_op_msg_section_get_kind`](../../docs/core_catalog/bindings/db.lm2#L18580)
- [`db\document\mcd_rpc_op_msg_section_get_length`](../../docs/core_catalog/bindings/db.lm2#L18581)
- [`db\document\mcd_rpc_op_msg_section_set_body`](../../docs/core_catalog/bindings/db.lm2#L18582)
- [`db\document\mcd_rpc_op_msg_section_set_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L18583)
- [`db\document\mcd_rpc_op_msg_section_set_identifier`](../../docs/core_catalog/bindings/db.lm2#L18584)
- [`db\document\mcd_rpc_op_msg_section_set_kind`](../../docs/core_catalog/bindings/db.lm2#L18585)
- [`db\document\mcd_rpc_op_msg_section_set_length`](../../docs/core_catalog/bindings/db.lm2#L18586)
- [`db\document\mcd_rpc_op_msg_set_checksum`](../../docs/core_catalog/bindings/db.lm2#L18587)
- [`db\document\mcd_rpc_op_msg_set_flag_bits`](../../docs/core_catalog/bindings/db.lm2#L18588)
- [`db\document\mcd_rpc_op_msg_set_sections_count`](../../docs/core_catalog/bindings/db.lm2#L18589)
- [`db\document\mcd_rpc_op_reply_get_documents`](../../docs/core_catalog/bindings/db.lm2#L18603)
- [`db\document\mcd_rpc_op_reply_get_documents_len`](../../docs/core_catalog/bindings/db.lm2#L18604)
- [`db\document\mcd_rpc_op_reply_get_number_returned`](../../docs/core_catalog/bindings/db.lm2#L18605)
- [`db\document\mcd_rpc_op_reply_get_response_flags`](../../docs/core_catalog/bindings/db.lm2#L18606)
- [`db\document\mcd_rpc_op_reply_get_starting_from`](../../docs/core_catalog/bindings/db.lm2#L18607)
- [`db\document\mcd_rpc_op_reply_set_documents`](../../docs/core_catalog/bindings/db.lm2#L18609)
- [`db\document\mcd_rpc_op_reply_set_number_returned`](../../docs/core_catalog/bindings/db.lm2#L18610)
- [`db\document\mcd_rpc_op_reply_set_response_flags`](../../docs/core_catalog/bindings/db.lm2#L18611)
- [`db\document\mcd_rpc_op_reply_set_starting_from`](../../docs/core_catalog/bindings/db.lm2#L18612)
- [`db\document\mcd_rpc_op_update_get_flags`](../../docs/core_catalog/bindings/db.lm2#L18613)
- [`db\document\mcd_rpc_op_update_get_selector`](../../docs/core_catalog/bindings/db.lm2#L18615)
- [`db\document\mcd_rpc_op_update_get_update`](../../docs/core_catalog/bindings/db.lm2#L18616)
- [`db\document\mcd_rpc_op_update_set_flags`](../../docs/core_catalog/bindings/db.lm2#L18617)
- [`db\document\mcd_rpc_op_update_set_selector`](../../docs/core_catalog/bindings/db.lm2#L18619)
- [`db\document\mcd_rpc_op_update_set_update`](../../docs/core_catalog/bindings/db.lm2#L18620)

### Sockets and addresses

| Arguments | Meaning and use |
| --- | --- |
| `client`, `stream` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `sock`, `addr`, `addrlen`, `socket`, `domain`, `type`, `protocol`, `backlog` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `expire_at`, `buf`, `buflen`, `iov`, `iovcnt`, `timeoutms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db\document\mongoc_client_set_sockettimeoutms`](../../docs/core_catalog/bindings/db.lm2#L18977)
- [`db\document\mongoc_socket_accept`](../../docs/core_catalog/bindings/db.lm2#L19228)
- [`db\document\mongoc_socket_bind`](../../docs/core_catalog/bindings/db.lm2#L19229)
- [`db\document\mongoc_socket_check_closed`](../../docs/core_catalog/bindings/db.lm2#L19230)
- [`db\document\mongoc_socket_close`](../../docs/core_catalog/bindings/db.lm2#L19231)
- [`db\document\mongoc_socket_connect`](../../docs/core_catalog/bindings/db.lm2#L19232)
- [`db\document\mongoc_socket_destroy`](../../docs/core_catalog/bindings/db.lm2#L19233)
- [`db\document\mongoc_socket_errno`](../../docs/core_catalog/bindings/db.lm2#L19234)
- [`db\document\mongoc_socket_getnameinfo`](../../docs/core_catalog/bindings/db.lm2#L19235)
- [`db\document\mongoc_socket_getsockname`](../../docs/core_catalog/bindings/db.lm2#L19236)
- [`db\document\mongoc_socket_inet_ntop`](../../docs/core_catalog/bindings/db.lm2#L19237)
- [`db\document\mongoc_socket_listen`](../../docs/core_catalog/bindings/db.lm2#L19238)
- [`db\document\mongoc_socket_new`](../../docs/core_catalog/bindings/db.lm2#L19239)
- [`db\document\mongoc_socket_poll`](../../docs/core_catalog/bindings/db.lm2#L19240)
- [`db\document\mongoc_socket_recv`](../../docs/core_catalog/bindings/db.lm2#L19241)
- [`db\document\mongoc_socket_send`](../../docs/core_catalog/bindings/db.lm2#L19242)
- [`db\document\mongoc_socket_sendv`](../../docs/core_catalog/bindings/db.lm2#L19243)
- [`db\document\mongoc_socket_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L19244)
- [`db\document\mongoc_stream_socket_get_socket`](../../docs/core_catalog/bindings/db.lm2#L19263)
- [`db\document\mongoc_stream_socket_new`](../../docs/core_catalog/bindings/db.lm2#L19264)

### Byte streams and transfer configuration

| Arguments | Meaning and use |
| --- | --- |
| `stream`, `client` | The operation’s object: client, database, collection, session, cursor or builder. Commands use the prepared object; destroy releases that client-side object. |
| `error` | Storage for a diagnostic error, command reply or result. Read BSON replies after a successful call and release them according to document ownership. |
| `flags` | RPC header/section fields: operation type, length, request/response identifiers, flags and the selected section index. |
| `host`, `fd`, `path` | A socket or destination address. addrlen is the address-structure size; domain/type/protocol select the socket family and kind. |
| `timeout_msec`, `buf`, `count`, `iov`, `iovcnt`, `min_bytes`, `timeout_ms` | A buffer/buffer array, transfer size and wait limit. Names ending in msec/ms use milliseconds; expire_at is the absolute deadline defined by the socket API. |
| `level`, `optname`, `optval`, `optlen`, `initiator`, `user_data`, `events` | Socket-option level/name, value and its size; initiator creates a stream using user_data, while events selects awaited events. |

- [`db\document\mongoc_client_get_handshake_description`](../../docs/core_catalog/bindings/db.lm2#L18922)
- [`db\document\mongoc_client_set_stream_initiator`](../../docs/core_catalog/bindings/db.lm2#L18979)
- [`db\document\mongoc_handshake_data_append`](../../docs/core_catalog/bindings/db.lm2#L19142)
- [`db\document\mongoc_stream_buffered_new`](../../docs/core_catalog/bindings/db.lm2#L19246)
- [`db\document\mongoc_stream_check_closed`](../../docs/core_catalog/bindings/db.lm2#L19247)
- [`db\document\mongoc_stream_close`](../../docs/core_catalog/bindings/db.lm2#L19248)
- [`db\document\mongoc_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L19249)
- [`db\document\mongoc_stream_failed`](../../docs/core_catalog/bindings/db.lm2#L19250)
- [`db\document\mongoc_stream_file_get_fd`](../../docs/core_catalog/bindings/db.lm2#L19251)
- [`db\document\mongoc_stream_file_new`](../../docs/core_catalog/bindings/db.lm2#L19252)
- [`db\document\mongoc_stream_file_new_for_path`](../../docs/core_catalog/bindings/db.lm2#L19253)
- [`db\document\mongoc_stream_flush`](../../docs/core_catalog/bindings/db.lm2#L19254)
- [`db\document\mongoc_stream_get_base_stream`](../../docs/core_catalog/bindings/db.lm2#L19255)
- [`db\document\mongoc_stream_get_tls_stream`](../../docs/core_catalog/bindings/db.lm2#L19256)
- [`db\document\mongoc_stream_poll`](../../docs/core_catalog/bindings/db.lm2#L19258) — Poll a set of streams
- [`db\document\mongoc_stream_read`](../../docs/core_catalog/bindings/db.lm2#L19259)
- [`db\document\mongoc_stream_readv`](../../docs/core_catalog/bindings/db.lm2#L19260)
- [`db\document\mongoc_stream_setsockopt`](../../docs/core_catalog/bindings/db.lm2#L19261)
- [`db\document\mongoc_stream_should_retry`](../../docs/core_catalog/bindings/db.lm2#L19262)
- [`db\document\mongoc_stream_timed_out`](../../docs/core_catalog/bindings/db.lm2#L19265)
- [`db\document\mongoc_stream_tls_handshake`](../../docs/core_catalog/bindings/db.lm2#L19266)
- [`db\document\mongoc_stream_tls_handshake_block`](../../docs/core_catalog/bindings/db.lm2#L19267)
- [`db\document\mongoc_stream_tls_new_with_hostname`](../../docs/core_catalog/bindings/db.lm2#L19268)
- [`db\document\mongoc_stream_tls_openssl_new`](../../docs/core_catalog/bindings/db.lm2#L19269)
- [`db\document\mongoc_stream_tls_secure_channel_new`](../../docs/core_catalog/bindings/db.lm2#L19270)
- [`db\document\mongoc_stream_tls_secure_transport_new`](../../docs/core_catalog/bindings/db.lm2#L19271)
- [`db\document\mongoc_stream_write`](../../docs/core_catalog/bindings/db.lm2#L19272)
- [`db\document\mongoc_stream_writev`](../../docs/core_catalog/bindings/db.lm2#L19273)

[All operator groups](../operators.en.md) · [Document databases](db-document.en.md)
