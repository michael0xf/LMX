# enet

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

<a id="library-systems-enet"></a>
## enet

Надёжная передача по UDP использует встроенные в узлы C-списки для внутренних очередей. Эти операции коллекций доступны без сетевого узла.

[Справка библиотеки](../../docs/core_catalog/bindings/systems_enet.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/systems_enet.lm3) · [Каталог операций](../../docs/core_catalog/catalog/systems_enet.lmx)

### Пример

Подсчёт трёх узлов в инициализированном списке ENet.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_enet\capi_7c035c48814806b1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_arg1` | A live ENetList initialized by enet\_list\_clear, with three distinct live ENetListNode objects inserted before the sentinel. |

Условия примера:

- Each node is inserted only once and belongs to this list. The fixture does not modify the list during counting.
- The list borrows node storage and does not free nodes. Keep the sentinel and every linked node alive until removal or fixture cleanup.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/systems_enet.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `enet/callbacks.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\enet_free`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/callbacks.h#L22) | `extern void enet_free ( void * )` |
| [`net\enet_malloc`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/callbacks.h#L21) | `extern void * enet_malloc ( size_t )` |

#### `enet/enet.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\enet_address_get_host`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L558) | Attempts to do a reverse lookup of the host field in the address parameter. `ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )` |
| [`net\enet_address_get_host_ip`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L548) | Gives the printable form of the IP address specified in the address parameter. `ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )` |
| [`net\enet_address_set_host`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L538) | Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful. `ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )` |
| [`net\enet_address_set_host_ip`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L528) | Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful. `ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )` |
| [`net\enet_crc32`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L565) | `ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )` |
| [`net\enet_deinitialize`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L474) | Shuts down ENet globally. `ENET_API void enet_deinitialize ( void )` |
| [`net\enet_host_bandwidth_limit`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L577) | `ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )` |
| [`net\enet_host_bandwidth_throttle`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L578) | `extern void enet_host_bandwidth_throttle ( ENetHost * )` |
| [`net\enet_host_broadcast`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L573) | `ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )` |
| [`net\enet_host_channel_limit`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L576) | `ENET_API void enet_host_channel_limit ( ENetHost * , size_t )` |
| [`net\enet_host_check_events`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L570) | `ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )` |
| [`net\enet_host_compress`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L574) | `ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )` |
| [`net\enet_host_compress_with_range_coder`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L575) | `ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )` |
| [`net\enet_host_connect`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L569) | `ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )` |
| [`net\enet_host_create`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L567) | `ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )` |
| [`net\enet_host_destroy`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L568) | `ENET_API void enet_host_destroy ( ENetHost * )` |
| [`net\enet_host_flush`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L572) | `ENET_API void enet_host_flush ( ENetHost * )` |
| [`net\enet_host_random`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L580) | `extern enet_uint32 enet_host_random ( ENetHost * )` |
| [`net\enet_host_random_seed`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L579) | `extern enet_uint32 enet_host_random_seed ( void )` |
| [`net\enet_host_service`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L571) | `ENET_API int enet_host_service ( ENetHost * , ENetEvent * , enet_uint32 )` |
| [`net\enet_initialize`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L459) | `ENET_API int enet_initialize ( void )` |
| [`net\enet_initialize_with_callbacks`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L468) | `ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )` |
| [`net\enet_linked_version`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L480) | Gives the linked version of the ENet library. `ENET_API ENetVersion enet_linked_version ( void )` |
| [`net\enet_packet_create`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L562) | `ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )` |
| [`net\enet_packet_destroy`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L563) | `ENET_API void enet_packet_destroy ( ENetPacket * )` |
| [`net\enet_packet_resize`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L564) | `ENET_API int enet_packet_resize ( ENetPacket * , size_t )` |
| [`net\enet_peer_disconnect`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L588) | `ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )` |
| [`net\enet_peer_disconnect_later`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L590) | `ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )` |
| [`net\enet_peer_disconnect_now`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L589) | `ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )` |
| [`net\enet_peer_dispatch_incoming_reliable_commands`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L600) | `extern void enet_peer_dispatch_incoming_reliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )` |
| [`net\enet_peer_dispatch_incoming_unreliable_commands`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L599) | `extern void enet_peer_dispatch_incoming_unreliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )` |
| [`net\enet_peer_has_outgoing_commands`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L594) | `extern int enet_peer_has_outgoing_commands ( ENetPeer * )` |
| [`net\enet_peer_on_connect`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L601) | `extern void enet_peer_on_connect ( ENetPeer * )` |
| [`net\enet_peer_on_disconnect`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L602) | `extern void enet_peer_on_disconnect ( ENetPeer * )` |
| [`net\enet_peer_ping`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L584) | `ENET_API void enet_peer_ping ( ENetPeer * )` |
| [`net\enet_peer_ping_interval`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L585) | `ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )` |
| [`net\enet_peer_queue_acknowledgement`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L598) | `extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )` |
| [`net\enet_peer_queue_incoming_command`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L597) | `extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )` |
| [`net\enet_peer_queue_outgoing_command`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L596) | `extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )` |
| [`net\enet_peer_receive`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L583) | `ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )` |
| [`net\enet_peer_reset`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L587) | `ENET_API void enet_peer_reset ( ENetPeer * )` |
| [`net\enet_peer_reset_queues`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L593) | `extern void enet_peer_reset_queues ( ENetPeer * )` |
| [`net\enet_peer_send`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L582) | `ENET_API int enet_peer_send ( ENetPeer * , enet_uint8 , ENetPacket * )` |
| [`net\enet_peer_setup_outgoing_command`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L595) | `extern void enet_peer_setup_outgoing_command ( ENetPeer * , ENetOutgoingCommand * )` |
| [`net\enet_peer_throttle`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L592) | `extern int enet_peer_throttle ( ENetPeer * , enet_uint32 )` |
| [`net\enet_peer_throttle_configure`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L591) | `ENET_API void enet_peer_throttle_configure ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )` |
| [`net\enet_peer_timeout`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L586) | `ENET_API void enet_peer_timeout ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )` |
| [`net\enet_protocol_command_size`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L609) | `extern size_t enet_protocol_command_size ( enet_uint8 )` |
| [`net\enet_range_coder_compress`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L606) | `ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )` |
| [`net\enet_range_coder_create`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L604) | `ENET_API void * enet_range_coder_create ( void )` |
| [`net\enet_range_coder_decompress`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L607) | `ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )` |
| [`net\enet_range_coder_destroy`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L605) | `ENET_API void enet_range_coder_destroy ( void * )` |
| [`net\enet_socket_accept`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L503) | `ENET_API ENetSocket enet_socket_accept ( ENetSocket , ENetAddress * )` |
| [`net\enet_socket_bind`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L500) | `ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )` |
| [`net\enet_socket_connect`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L504) | `ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )` |
| [`net\enet_socket_create`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L499) | `ENET_API ENetSocket enet_socket_create ( ENetSocketType )` |
| [`net\enet_socket_destroy`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L511) | `ENET_API void enet_socket_destroy ( ENetSocket )` |
| [`net\enet_socket_get_address`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L501) | `ENET_API int enet_socket_get_address ( ENetSocket , ENetAddress * )` |
| [`net\enet_socket_get_option`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L509) | `ENET_API int enet_socket_get_option ( ENetSocket , ENetSocketOption , int * )` |
| [`net\enet_socket_listen`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L502) | `ENET_API int enet_socket_listen ( ENetSocket , int )` |
| [`net\enet_socket_receive`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L506) | `ENET_API int enet_socket_receive ( ENetSocket , ENetAddress * , ENetBuffer * , size_t )` |
| [`net\enet_socket_send`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L505) | `ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )` |
| [`net\enet_socket_set_option`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L508) | `ENET_API int enet_socket_set_option ( ENetSocket , ENetSocketOption , int )` |
| [`net\enet_socket_shutdown`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L510) | `ENET_API int enet_socket_shutdown ( ENetSocket , ENetSocketShutdown )` |
| [`net\enet_socket_wait`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L507) | `ENET_API int enet_socket_wait ( ENetSocket , enet_uint32 * , enet_uint32 )` |
| [`net\enet_socketset_select`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L512) | `ENET_API int enet_socketset_select ( ENetSocket , ENetSocketSet * , ENetSocketSet * , enet_uint32 )` |
| [`net\enet_time_get`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L490) | `ENET_API enet_uint32 enet_time_get ( void )` |
| [`net\enet_time_set`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L494) | Sets the current wall-time in milliseconds. `ENET_API void enet_time_set ( enet_uint32 )` |

#### `enet/list.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\enet_list_clear`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/list.h#L23) | `extern void enet_list_clear ( ENetList * )` |
| [`net\enet_list_insert`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/list.h#L25) | `extern ENetListIterator enet_list_insert ( ENetListIterator , void * )` |
| [`net\enet_list_move`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/list.h#L27) | `extern ENetListIterator enet_list_move ( ENetListIterator , void * , void * )` |
| [`net\enet_list_remove`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/list.h#L26) | `extern void * enet_list_remove ( ENetListIterator )` |
| [`net\enet_list_size`](../../third_party/lmx_c99_compact/vendor/enet/include/enet/list.h#L29) | `extern size_t enet_list_size ( ENetList * )` |

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
