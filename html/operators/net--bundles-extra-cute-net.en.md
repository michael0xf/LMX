# cute_net

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

<a id="library-bundles-extra-cute-net"></a>
## cute_net

Client/server packet transport, endpoint values and connection tokens. Networking resources need explicit lifecycle management; endpoint comparisons are local pure operations.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_net.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_net.lmx)

### Example

Compare two identical IPv4 loopback endpoints without opening a socket.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_net\capi_250538f5fde876c0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `a` | A cn\_endpoint\_t value with type CN\_ADDRESS\_TYPE\_IPV4, IPv4 bytes \[127, 0, 0, 1\], port 4000. |
| `b` | A separate cn\_endpoint\_t value with the same type, address bytes and port 4000. |

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_net.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\cn_client_connect`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357) | The client will make an attempt to connect to all servers listed in the connect token, one after another. `cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )` |
| [`net\cn_client_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340) | `cn_client_t * cn_client_create ( uint16_t port , uint64_t application_id , bool use_ipv6 , void * user_allocator_context )` |
| [`net\cn_client_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348) | `void cn_client_destroy ( cn_client_t * client )` |
| [`net\cn_client_disconnect`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358) | `void cn_client_disconnect ( cn_client_t * client )` |
| [`net\cn_client_enable_network_simulator`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415) | `void cn_client_enable_network_simulator ( cn_client_t * client , double latency , double jitter , double drop_chance , double duplicate_chance )` |
| [`net\cn_client_free_packet`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370) | `void cn_client_free_packet ( cn_client_t * client , void * packet )` |
| [`net\cn_client_get_incoming_kbps_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418) | `float cn_client_get_incoming_kbps_estimate ( cn_client_t * client )` |
| [`net\cn_client_get_outgoing_kbps_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419) | `float cn_client_get_outgoing_kbps_estimate ( cn_client_t * client )` |
| [`net\cn_client_get_packet_loss_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416) | `float cn_client_get_packet_loss_estimate ( cn_client_t * client )` |
| [`net\cn_client_get_rtt_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417) | `float cn_client_get_rtt_estimate ( cn_client_t * client )` |
| [`net\cn_client_pop_packet`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369) | `bool cn_client_pop_packet ( cn_client_t * client , void * * packet , int * size , bool * was_sent_reliably )` |
| [`net\cn_client_send`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397) | Sends a packet to the server. `cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )` |
| [`net\cn_client_state_get`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413) | `cn_client_state_t cn_client_state_get ( const cn_client_t * client )` |
| [`net\cn_client_state_string`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414) | `const char * cn_client_state_string ( cn_client_state_t state )` |
| [`net\cn_client_update`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363) | You should call this one per game loop after calling \`cn\_client\_connect\`. `void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )` |
| [`net\cn_crypto_generate_key`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290) | Generates a cryptography key in a cryptographically secure way. `cn_crypto_key_t cn_crypto_generate_key ( )` |
| [`net\cn_crypto_random_bytes`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295) | Fills a buffer in a cryptographically secure way (i.e. a slow way). `void cn_crypto_random_bytes ( void * data , int byte_count )` |
| [`net\cn_crypto_sign_keygen`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300) | Generates a cryptographically secure keypair, used for facilitating connect tokens. `void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )` |
| [`net\cn_endpoint_equals`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279) | `int cn_endpoint_equals ( cn_endpoint_t a , cn_endpoint_t b )` |
| [`net\cn_endpoint_init`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277) | `int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )` |
| [`net\cn_endpoint_to_string`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278) | `void cn_endpoint_to_string ( cn_endpoint_t endpoint , char * buffer , int buffer_size )` |
| [`net\cn_error_failure`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L576) | `CN_INLINE cn_result_t cn_error_failure ( const char * details )` |
| [`net\cn_error_success`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L577) | `CN_INLINE cn_result_t cn_error_success ( void )` |
| [`net\cn_generate_connect_token`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318) | Generates a connect token, useable by clients to authenticate and securely connect to a server. `cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )` |
| [`net\cn_is_error`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L575) | `CN_INLINE bool cn_is_error ( cn_result_t result )` |
| [`net\cn_server_config_defaults`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446) | `CN_INLINE cn_server_config_t cn_server_config_defaults ( void )` |
| [`net\cn_server_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457) | `cn_server_t * cn_server_create ( cn_server_config_t config )` |
| [`net\cn_server_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458) | `void cn_server_destroy ( cn_server_t * server )` |
| [`net\cn_server_disconnect_client`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510) | `void cn_server_disconnect_client ( cn_server_t * server , int client_index , bool notify_client )` |
| [`net\cn_server_enable_network_simulator`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557) | `void cn_server_enable_network_simulator ( cn_server_t * server , double latency , double jitter , double drop_chance , double duplicate_chance )` |
| [`net\cn_server_free_packet`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507) | `void cn_server_free_packet ( cn_server_t * server , int client_index , void * data )` |
| [`net\cn_server_get_incoming_kbps_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560) | `float cn_server_get_incoming_kbps_estimate ( cn_server_t * server , int client_index )` |
| [`net\cn_server_get_outgoing_kbps_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561) | `float cn_server_get_outgoing_kbps_estimate ( cn_server_t * server , int client_index )` |
| [`net\cn_server_get_packet_loss_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558) | `float cn_server_get_packet_loss_estimate ( cn_server_t * server , int client_index )` |
| [`net\cn_server_get_rtt_estimate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559) | `float cn_server_get_rtt_estimate ( cn_server_t * server , int client_index )` |
| [`net\cn_server_is_client_connected`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538) | `bool cn_server_is_client_connected ( cn_server_t * server , int client_index )` |
| [`net\cn_server_pop_event`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506) | Server events notify of when a client connects/disconnects, or has sent a payload packet. `bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )` |
| [`net\cn_server_send`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537) | Sends a packet to the client. `cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )` |
| [`net\cn_server_set_public_ip`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555) | `void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )` |
| [`net\cn_server_start`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466) | Starts up the server, ready to receive new client connections. `cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )` |
| [`net\cn_server_stop`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467) | `void cn_server_stop ( cn_server_t * server )` |
| [`net\cn_server_update`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509) | `void cn_server_update ( cn_server_t * server , double dt , uint64_t current_time )` |

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
