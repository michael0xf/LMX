# lwIP — lwip/acd.h … lwip/nd6.h

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

<a id="library-control-extra-lwip"></a>
## lwIP

Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. Операции над адресами не требуют работающего сетевого интерфейса.

[Справка библиотеки](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/control_extra_lwip.lm3) · [Каталог операций](../../docs/core_catalog/catalog/control_extra_lwip.lmx)

### Пример

Проверка полной IPv4-маски подсети 255.255.255.255.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_lwip\capi_d07e10ad3700a329(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `netmask` | `4294967295` — The all-ones 32-bit mask; its bytes are identical in host and network order. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `lwip/acd.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\acd_add`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L92) | `err_t acd_add ( struct netif * netif , struct acd * acd , acd_conflict_callback_t acd_conflict_callback )` |
| [`net\acd_arp_reply`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L97) | `void acd_arp_reply ( struct netif * netif , struct etharp_hdr * hdr )` |
| [`net\acd_netif_ip_addr_changed`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L100) | `void acd_netif_ip_addr_changed ( struct netif * netif , const ip_addr_t * old_addr , const ip_addr_t * new_addr )` |
| [`net\acd_network_changed_link_down`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L99) | `void acd_network_changed_link_down ( struct netif * netif )` |
| [`net\acd_remove`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L94) | `void acd_remove ( struct netif * netif , struct acd * acd )` |
| [`net\acd_start`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L95) | `err_t acd_start ( struct netif * netif , struct acd * acd , ip4_addr_t ipaddr )` |
| [`net\acd_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L96) | `err_t acd_stop ( struct acd * acd )` |
| [`net\acd_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/acd.h#L98) | `void acd_tmr ( void )` |

#### `lwip/altcp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\altcp_abort`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L113) | `void altcp_abort ( struct altcp_pcb * conn )` |
| [`net\altcp_accept`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L97) | `void altcp_accept ( struct altcp_pcb * conn , altcp_accept_fn accept )` |
| [`net\altcp_arg`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L96) | `void altcp_arg ( struct altcp_pcb * conn , void * arg )` |
| [`net\altcp_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L104) | `err_t altcp_bind ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port )` |
| [`net\altcp_close`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L114) | `err_t altcp_close ( struct altcp_pcb * conn )` |
| [`net\altcp_connect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L105) | `err_t altcp_connect ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port , altcp_connected_fn connected )` |
| [`net\altcp_dbg_get_tcp_state`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L139) | `enum tcp_state altcp_dbg_get_tcp_state ( struct altcp_pcb * conn )` |
| [`net\altcp_err`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L101) | `void altcp_err ( struct altcp_pcb * conn , altcp_err_fn err )` |
| [`net\altcp_get_ip`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L130) | `ip_addr_t * altcp_get_ip ( struct altcp_pcb * conn , int local )` |
| [`net\altcp_get_port`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L131) | `u16_t altcp_get_port ( struct altcp_pcb * conn , int local )` |
| [`net\altcp_get_tcp_addrinfo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L129) | `err_t altcp_get_tcp_addrinfo ( struct altcp_pcb * conn , int local , ip_addr_t * addr , u16_t * port )` |
| [`net\altcp_keepalive_disable`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L134) | `void altcp_keepalive_disable ( struct altcp_pcb * conn )` |
| [`net\altcp_keepalive_enable`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L135) | `void altcp_keepalive_enable ( struct altcp_pcb * conn , u32_t idle , u32_t intvl , u32_t count )` |
| [`net\altcp_listen_with_backlog_and_err`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L108) | `struct altcp_pcb * altcp_listen_with_backlog_and_err ( struct altcp_pcb * conn , u8_t backlog , err_t * err )` |
| [`net\altcp_mss`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L120) | `u16_t altcp_mss ( struct altcp_pcb * conn )` |
| [`net\altcp_nagle_disable`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L123) | `void altcp_nagle_disable ( struct altcp_pcb * conn )` |
| [`net\altcp_nagle_disabled`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L125) | `int altcp_nagle_disabled ( struct altcp_pcb * conn )` |
| [`net\altcp_nagle_enable`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L124) | `void altcp_nagle_enable ( struct altcp_pcb * conn )` |
| [`net\altcp_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L92) | `struct altcp_pcb * altcp_new ( altcp_allocator_t * allocator )` |
| [`net\altcp_new_ip6`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L93) | `struct altcp_pcb * altcp_new_ip6 ( altcp_allocator_t * allocator )` |
| [`net\altcp_new_ip_type`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L94) | `struct altcp_pcb * altcp_new_ip_type ( altcp_allocator_t * allocator , u8_t ip_type )` |
| [`net\altcp_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L118) | `err_t altcp_output ( struct altcp_pcb * conn )` |
| [`net\altcp_poll`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L100) | `void altcp_poll ( struct altcp_pcb * conn , altcp_poll_fn poll , u8_t interval )` |
| [`net\altcp_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L98) | `void altcp_recv ( struct altcp_pcb * conn , altcp_recv_fn recv )` |
| [`net\altcp_recved`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L103) | `void altcp_recved ( struct altcp_pcb * conn , u16_t len )` |
| [`net\altcp_sent`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L99) | `void altcp_sent ( struct altcp_pcb * conn , altcp_sent_fn sent )` |
| [`net\altcp_setprio`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L127) | `void altcp_setprio ( struct altcp_pcb * conn , u8_t prio )` |
| [`net\altcp_shutdown`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L115) | `err_t altcp_shutdown ( struct altcp_pcb * conn , int shut_rx , int shut_tx )` |
| [`net\altcp_sndbuf`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L121) | `u16_t altcp_sndbuf ( struct altcp_pcb * conn )` |
| [`net\altcp_sndqueuelen`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L122) | `u16_t altcp_sndqueuelen ( struct altcp_pcb * conn )` |
| [`net\altcp_write`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp.h#L117) | `err_t altcp_write ( struct altcp_pcb * conn , const void * dataptr , u16_t len , u8_t apiflags )` |

#### `lwip/altcp_tcp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\altcp_tcp_alloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tcp.h#L61) | `struct altcp_pcb * altcp_tcp_alloc ( void * arg , u8_t ip_type )` |
| [`net\altcp_tcp_new_ip_type`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tcp.h#L56) | `struct altcp_pcb * altcp_tcp_new_ip_type ( u8_t ip_type )` |
| [`net\altcp_tcp_wrap`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tcp.h#L64) | `struct altcp_pcb * altcp_tcp_wrap ( struct tcp_pcb * tpcb )` |

#### `lwip/altcp_tls.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\altcp_tls_alloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L145) | Create new ALTCP\_TLS layer pcb and its inner tcp pcb. `struct altcp_pcb * altcp_tls_alloc ( void * arg , u8_t ip_type )` |
| [`net\altcp_tls_config_server_add_privkey_cert`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L78) | Add a certificate to an ALTCP\_TLS server configuration handle `err_t altcp_tls_config_server_add_privkey_cert ( struct altcp_tls_config * config , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )` |
| [`net\altcp_tls_configure_alpn_protocols`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L111) | Configure ALPN TLS extension Example:<br> static const char \*g\_alpn\_protocols\[\] = { "x-amzn-mqtt-ca", NULL };<br> tls\_config = altcp\_tls\_create\_config\_client(ca, ca\_len);<br> altcp\_tls\_conf\_alpn\_protocols(tls\_config, g\_alpn\_protocols);<br> `int altcp_tls_configure_alpn_protocols ( struct altcp_tls_config * conf , const char * * protos )` |
| [`net\altcp_tls_context`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L151) | Return pointer to internal TLS context so application can tweak it. `void * altcp_tls_context ( struct altcp_pcb * conn )` |
| [`net\altcp_tls_create_config_client`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L95) | Create an ALTCP\_TLS client configuration handle `struct altcp_tls_config * altcp_tls_create_config_client ( const u8_t * cert , size_t cert_len )` |
| [`net\altcp_tls_create_config_client_2wayauth`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L100) | Create an ALTCP\_TLS client configuration handle with two-way server/client authentication `struct altcp_tls_config * altcp_tls_create_config_client_2wayauth ( const u8_t * ca , size_t ca_len , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )` |
| [`net\altcp_tls_create_config_server`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L73) | Create an ALTCP\_TLS server configuration handle prepared for multiple certificates `struct altcp_tls_config * altcp_tls_create_config_server ( u8_t cert_count )` |
| [`net\altcp_tls_create_config_server_privkey_cert`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L88) | Create an ALTCP\_TLS server configuration handle with one certificate (short version of calling altcp\_tls\_create\_config\_server and altcp\_tls\_config\_server\_add\_privkey\_cert) `struct altcp_tls_config * altcp_tls_create_config_server_privkey_cert ( const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )` |
| [`net\altcp_tls_free_config`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L116) | Free an ALTCP\_TLS configuration handle `void altcp_tls_free_config ( struct altcp_tls_config * conf )` |
| [`net\altcp_tls_free_entropy`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L127) | Free an ALTCP\_TLS global entropy instance. `void altcp_tls_free_entropy ( void )` |
| [`net\altcp_tls_free_session`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L188) | Free allocated data inside a TLS session buffer. `void altcp_tls_free_session ( struct altcp_tls_session * dest )` |
| [`net\altcp_tls_get_session`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L175) | Save current connected session to reuse it later. `err_t altcp_tls_get_session ( struct altcp_pcb * conn , struct altcp_tls_session * dest )` |
| [`net\altcp_tls_init_session`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L168) | Initialise a TLS session buffer. `void altcp_tls_init_session ( struct altcp_tls_session * dest )` |
| [`net\altcp_tls_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L137) | Create new ALTCP\_TLS pcb and its inner tcp pcb `struct altcp_pcb * altcp_tls_new ( struct altcp_tls_config * config , u8_t ip_type )` |
| [`net\altcp_tls_set_session`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L182) | Restore a previously saved session. `err_t altcp_tls_set_session ( struct altcp_pcb * conn , struct altcp_tls_session * from )` |
| [`net\altcp_tls_wrap`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/altcp_tls.h#L132) | Create new ALTCP\_TLS layer wrapping an existing pcb as inner connection (e.g. TLS over TCP) `struct altcp_pcb * altcp_tls_wrap ( struct altcp_tls_config * config , struct altcp_pcb * inner_pcb )` |

#### `lwip/api.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\netconn_accept`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L333) | `err_t netconn_accept ( struct netconn * conn , struct netconn * * new_conn )` |
| [`net\netconn_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L326) | `err_t netconn_bind ( struct netconn * conn , const ip_addr_t * addr , u16_t port )` |
| [`net\netconn_bind_if`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L327) | `err_t netconn_bind_if ( struct netconn * conn , u8_t if_idx )` |
| [`net\netconn_close`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L350) | `err_t netconn_close ( struct netconn * conn )` |
| [`net\netconn_connect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L328) | `err_t netconn_connect ( struct netconn * conn , const ip_addr_t * addr , u16_t port )` |
| [`net\netconn_delete`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L315) | `err_t netconn_delete ( struct netconn * conn )` |
| [`net\netconn_disconnect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L329) | `err_t netconn_disconnect ( struct netconn * conn )` |
| [`net\netconn_err`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L369) | `err_t netconn_err ( struct netconn * conn )` |
| [`net\netconn_getaddr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L319) | `err_t netconn_getaddr ( struct netconn * conn , ip_addr_t * addr , u16_t * port , u8_t local )` |
| [`net\netconn_gethostbyname`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L364) | `err_t netconn_gethostbyname ( const char * name , ip_addr_t * addr )` |
| [`net\netconn_gethostbyname_addrtype`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L361) | `err_t netconn_gethostbyname_addrtype ( const char * name , ip_addr_t * addr , u8_t dns_addrtype )` |
| [`net\netconn_join_leave_group`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L354) | `err_t netconn_join_leave_group ( struct netconn * conn , const ip_addr_t * multiaddr , const ip_addr_t * netif_addr , enum netconn_igmp join_or_leave )` |
| [`net\netconn_join_leave_group_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L356) | `err_t netconn_join_leave_group_netif ( struct netconn * conn , const ip_addr_t * multiaddr , u8_t if_idx , enum netconn_igmp join_or_leave )` |
| [`net\netconn_listen_with_backlog`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L330) | `err_t netconn_listen_with_backlog ( struct netconn * conn , u8_t backlog )` |
| [`net\netconn_new_with_proto_and_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L312) | `struct netconn * netconn_new_with_proto_and_callback ( enum netconn_type t , u8_t proto , netconn_callback callback )` |
| [`net\netconn_prepare_delete`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L314) | `err_t netconn_prepare_delete ( struct netconn * conn )` |
| [`net\netconn_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L334) | `err_t netconn_recv ( struct netconn * conn , struct netbuf * * new_buf )` |
| [`net\netconn_recv_tcp_pbuf`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L337) | `err_t netconn_recv_tcp_pbuf ( struct netconn * conn , struct pbuf * * new_buf )` |
| [`net\netconn_recv_tcp_pbuf_flags`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L338) | `err_t netconn_recv_tcp_pbuf_flags ( struct netconn * conn , struct pbuf * * new_buf , u8_t apiflags )` |
| [`net\netconn_recv_udp_raw_netbuf`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L335) | `err_t netconn_recv_udp_raw_netbuf ( struct netconn * conn , struct netbuf * * new_buf )` |
| [`net\netconn_recv_udp_raw_netbuf_flags`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L336) | `err_t netconn_recv_udp_raw_netbuf_flags ( struct netconn * conn , struct netbuf * * new_buf , u8_t apiflags )` |
| [`net\netconn_send`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L342) | `err_t netconn_send ( struct netconn * conn , struct netbuf * buf )` |
| [`net\netconn_sendto`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L340) | `err_t netconn_sendto ( struct netconn * conn , struct netbuf * buf , const ip_addr_t * addr , u16_t port )` |
| [`net\netconn_shutdown`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L351) | `err_t netconn_shutdown ( struct netconn * conn , u8_t shut_rx , u8_t shut_tx )` |
| [`net\netconn_tcp_recvd`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L339) | `err_t netconn_tcp_recvd ( struct netconn * conn , size_t len )` |
| [`net\netconn_thread_cleanup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L422) | `void netconn_thread_cleanup ( void )` |
| [`net\netconn_thread_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L421) | `void netconn_thread_init ( void )` |
| [`net\netconn_write_partly`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L343) | `err_t netconn_write_partly ( struct netconn * conn , const void * dataptr , size_t size , u8_t apiflags , size_t * bytes_written )` |
| [`net\netconn_write_vectors_partly`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/api.h#L345) | `err_t netconn_write_vectors_partly ( struct netconn * conn , struct netvector * vectors , u16_t vectorcnt , u8_t apiflags , size_t * bytes_written )` |

#### `lwip/arch.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_fuzz_rand`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/arch.h#L390) | `u32_t lwip_fuzz_rand ( void )` |

#### `lwip/autoip.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\autoip_accept_packet`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L80) | `u8_t autoip_accept_packet ( struct netif * netif , const ip4_addr_t * addr )` |
| [`net\autoip_network_changed_link_down`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L76) | `void autoip_network_changed_link_down ( struct netif * netif )` |
| [`net\autoip_network_changed_link_up`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L75) | `void autoip_network_changed_link_up ( struct netif * netif )` |
| [`net\autoip_remove_struct`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L72) | `void autoip_remove_struct ( struct netif * netif )` |
| [`net\autoip_set_struct`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L71) | `void autoip_set_struct ( struct netif * netif , struct autoip * autoip )` |
| [`net\autoip_start`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L73) | `err_t autoip_start ( struct netif * netif )` |
| [`net\autoip_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L74) | `err_t autoip_stop ( struct netif * netif )` |
| [`net\autoip_supplied_address`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/autoip.h#L77) | `u8_t autoip_supplied_address ( struct netif * netif )` |

#### `lwip/def.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_htonl`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L101) | `u32_t lwip_htonl ( u32_t x )` |
| [`net\lwip_htons`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L96) | `u16_t lwip_htons ( u16_t x )` |
| [`net\lwip_itoa`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L133) | `void lwip_itoa ( char * result , size_t bufsize , int number )` |
| [`net\lwip_memcmp_consttime`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L159) | `int lwip_memcmp_consttime ( const void * s1 , const void * s2 , size_t len )` |
| [`net\lwip_stricmp`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L141) | `int lwip_stricmp ( const char * str1 , const char * str2 )` |
| [`net\lwip_strnicmp`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L137) | `int lwip_strnicmp ( const char * str1 , const char * str2 , size_t len )` |
| [`net\lwip_strnistr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L149) | `char * lwip_strnistr ( const char * buffer , const char * token , size_t n )` |
| [`net\lwip_strnstr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/def.h#L145) | `char * lwip_strnstr ( const char * buffer , const char * token , size_t n )` |

#### `lwip/dhcp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\dhcp_cleanup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L125) | `void dhcp_cleanup ( struct netif * netif )` |
| [`net\dhcp_coarse_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L136) | `void dhcp_coarse_tmr ( void )` |
| [`net\dhcp_fine_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L138) | `void dhcp_fine_tmr ( void )` |
| [`net\dhcp_inform`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L131) | `void dhcp_inform ( struct netif * netif )` |
| [`net\dhcp_network_changed_link_up`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L132) | `void dhcp_network_changed_link_up ( struct netif * netif )` |
| [`net\dhcp_release`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L128) | `err_t dhcp_release ( struct netif * netif )` |
| [`net\dhcp_release_and_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L130) | `void dhcp_release_and_stop ( struct netif * netif )` |
| [`net\dhcp_renew`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L127) | `err_t dhcp_renew ( struct netif * netif )` |
| [`net\dhcp_set_ntp_servers`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L144) | This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. `extern void dhcp_set_ntp_servers ( u8_t num_ntp_servers , const ip4_addr_t * ntp_server_addrs )` |
| [`net\dhcp_set_struct`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L122) | `void dhcp_set_struct ( struct netif * netif , struct dhcp * dhcp )` |
| [`net\dhcp_start`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L126) | `err_t dhcp_start ( struct netif * netif )` |
| [`net\dhcp_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L129) | `void dhcp_stop ( struct netif * netif )` |
| [`net\dhcp_supplied_address`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp.h#L134) | `u8_t dhcp_supplied_address ( const struct netif * netif )` |

#### `lwip/dhcp6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\dhcp6_cleanup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L79) | `void dhcp6_cleanup ( struct netif * netif )` |
| [`net\dhcp6_disable`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L83) | `void dhcp6_disable ( struct netif * netif )` |
| [`net\dhcp6_enable_stateful`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L81) | `err_t dhcp6_enable_stateful ( struct netif * netif )` |
| [`net\dhcp6_enable_stateless`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L82) | `err_t dhcp6_enable_stateless ( struct netif * netif )` |
| [`net\dhcp6_nd6_ra_trigger`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L87) | `void dhcp6_nd6_ra_trigger ( struct netif * netif , u8_t managed_addr_config , u8_t other_config )` |
| [`net\dhcp6_set_ntp_servers`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L93) | This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. `extern void dhcp6_set_ntp_servers ( u8_t num_ntp_servers , const ip_addr_t * ntp_server_addrs )` |
| [`net\dhcp6_set_struct`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L76) | `void dhcp6_set_struct ( struct netif * netif , struct dhcp6 * dhcp6 )` |
| [`net\dhcp6_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dhcp6.h#L85) | `void dhcp6_tmr ( void )` |

#### `lwip/dns.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\dns_gethostbyname`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L109) | `err_t dns_gethostbyname ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg )` |
| [`net\dns_gethostbyname_addrtype`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L111) | `err_t dns_gethostbyname_addrtype ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg , u8_t dns_addrtype )` |
| [`net\dns_getserver`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L108) | `const ip_addr_t * dns_getserver ( u8_t numdns )` |
| [`net\dns_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L105) | `void dns_init ( void )` |
| [`net\dns_local_addhost`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L121) | `err_t dns_local_addhost ( const char * hostname , const ip_addr_t * addr )` |
| [`net\dns_local_iterate`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L117) | `size_t dns_local_iterate ( dns_found_callback iterator_fn , void * iterator_arg )` |
| [`net\dns_local_lookup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L118) | `err_t dns_local_lookup ( const char * hostname , ip_addr_t * addr , u8_t dns_addrtype )` |
| [`net\dns_local_removehost`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L120) | `int dns_local_removehost ( const char * hostname , const ip_addr_t * addr )` |
| [`net\dns_setserver`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L107) | `void dns_setserver ( u8_t numdns , const ip_addr_t * dnsserver )` |
| [`net\dns_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/dns.h#L106) | `void dns_tmr ( void )` |

#### `lwip/err.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\err_to_errno`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/err.h#L110) | `int err_to_errno ( err_t err )` |
| [`net\lwip_strerr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/err.h#L104) | `extern const char * lwip_strerr ( err_t err )` |

#### `lwip/etharp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\etharp_acd_announce`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L93) | `err_t etharp_acd_announce ( struct netif * netif , const ip4_addr_t * ipaddr )` |
| [`net\etharp_acd_probe`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L92) | `err_t etharp_acd_probe ( struct netif * netif , const ip4_addr_t * ipaddr )` |
| [`net\etharp_add_static_entry`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L97) | `err_t etharp_add_static_entry ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr )` |
| [`net\etharp_cleanup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L89) | `void etharp_cleanup_netif ( struct netif * netif )` |
| [`net\etharp_find_addr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L78) | `ssize_t etharp_find_addr ( struct netif * netif , const ip4_addr_t * ipaddr , struct eth_addr * * eth_ret , const ip4_addr_t * * ip_ret )` |
| [`net\etharp_get_entry`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L80) | `int etharp_get_entry ( size_t i , ip4_addr_t * * ipaddr , struct netif * * netif , struct eth_addr * * eth_ret )` |
| [`net\etharp_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L101) | `void etharp_input ( struct pbuf * p , struct netif * netif )` |
| [`net\etharp_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L81) | `err_t etharp_output ( struct netif * netif , struct pbuf * q , const ip4_addr_t * ipaddr )` |
| [`net\etharp_query`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L82) | `err_t etharp_query ( struct netif * netif , const ip4_addr_t * ipaddr , struct pbuf * q )` |
| [`net\etharp_remove_static_entry`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L98) | `err_t etharp_remove_static_entry ( const ip4_addr_t * ipaddr )` |
| [`net\etharp_request`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L83) | `err_t etharp_request ( struct netif * netif , const ip4_addr_t * ipaddr )` |
| [`net\etharp_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/etharp.h#L77) | `void etharp_tmr ( void )` |

#### `lwip/ethip6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ethip6_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ethip6.h#L60) | `err_t ethip6_output ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr )` |

#### `lwip/icmp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\icmp_dest_unreach`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp.h#L81) | `void icmp_dest_unreach ( struct pbuf * p , enum icmp_dur_type t )` |
| [`net\icmp_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp.h#L80) | `void icmp_input ( struct pbuf * p , struct netif * inp )` |
| [`net\icmp_time_exceeded`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp.h#L82) | `void icmp_time_exceeded ( struct pbuf * p , enum icmp_te_type t )` |

#### `lwip/icmp6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\icmp6_dest_unreach`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L57) | `void icmp6_dest_unreach ( struct pbuf * p , enum icmp6_dur_code c )` |
| [`net\icmp6_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L56) | `void icmp6_input ( struct pbuf * p , struct netif * inp )` |
| [`net\icmp6_packet_too_big`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L58) | `void icmp6_packet_too_big ( struct pbuf * p , u32_t mtu )` |
| [`net\icmp6_param_problem`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L62) | `void icmp6_param_problem ( struct pbuf * p , enum icmp6_pp_code c , const void * pointer )` |
| [`net\icmp6_time_exceeded`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L59) | `void icmp6_time_exceeded ( struct pbuf * p , enum icmp6_te_code c )` |
| [`net\icmp6_time_exceeded_with_addrs`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/icmp6.h#L60) | `void icmp6_time_exceeded_with_addrs ( struct pbuf * p , enum icmp6_te_code c , const ip6_addr_t * src_addr , const ip6_addr_t * dest_addr )` |

#### `lwip/if_api.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_if_indextoname`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/if_api.h#L56) | `char * lwip_if_indextoname ( unsigned int ifindex , char * ifname )` |
| [`net\lwip_if_nametoindex`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/if_api.h#L57) | `unsigned int lwip_if_nametoindex ( const char * ifname )` |

#### `lwip/igmp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\igmp_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L90) | `void igmp_init ( void )` |
| [`net\igmp_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L95) | `void igmp_input ( struct pbuf * p , struct netif * inp , const ip4_addr_t * dest )` |
| [`net\igmp_joingroup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L96) | `err_t igmp_joingroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )` |
| [`net\igmp_joingroup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L97) | `err_t igmp_joingroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )` |
| [`net\igmp_leavegroup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L98) | `err_t igmp_leavegroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )` |
| [`net\igmp_leavegroup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L99) | `err_t igmp_leavegroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )` |
| [`net\igmp_lookfor_group`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L94) | `struct igmp_group * igmp_lookfor_group ( struct netif * ifp , const ip4_addr_t * addr )` |
| [`net\igmp_report_groups`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L93) | `void igmp_report_groups ( struct netif * netif )` |
| [`net\igmp_start`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L91) | `err_t igmp_start ( struct netif * netif )` |
| [`net\igmp_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L92) | `err_t igmp_stop ( struct netif * netif )` |
| [`net\igmp_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/igmp.h#L100) | `void igmp_tmr ( void )` |

#### `lwip/inet_chksum.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\inet_chksum`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L74) | `u16_t inet_chksum ( const void * dataptr , u16_t len )` |
| [`net\inet_chksum_pbuf`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L75) | `u16_t inet_chksum_pbuf ( struct pbuf * p )` |
| [`net\inet_chksum_pseudo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L81) | `u16_t inet_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip4_addr_t * src , const ip4_addr_t * dest )` |
| [`net\inet_chksum_pseudo_partial`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L83) | `u16_t inet_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip4_addr_t * src , const ip4_addr_t * dest )` |
| [`net\ip6_chksum_pseudo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L88) | `u16_t ip6_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip6_addr_t * src , const ip6_addr_t * dest )` |
| [`net\ip6_chksum_pseudo_partial`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L90) | `u16_t ip6_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip6_addr_t * src , const ip6_addr_t * dest )` |
| [`net\ip_chksum_pseudo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L95) | `u16_t ip_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip_addr_t * src , const ip_addr_t * dest )` |
| [`net\ip_chksum_pseudo_partial`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L97) | `u16_t ip_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip_addr_t * src , const ip_addr_t * dest )` |
| [`net\lwip_chksum_copy`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/inet_chksum.h#L77) | `u16_t lwip_chksum_copy ( void * dst , const void * src , u16_t len )` |

#### `lwip/init.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/init.h#L94) | `void lwip_init ( void )` |

#### `lwip/ip.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip.h#L286) | `err_t ip_input ( struct pbuf * p , struct netif * inp )` |

#### `lwip/ip4.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip4_debug_print`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L98) | `void ip4_debug_print ( struct pbuf * p )` |
| [`net\ip4_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L71) | `err_t ip4_input ( struct pbuf * p , struct netif * inp )` |
| [`net\ip4_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L72) | `err_t ip4_output ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto )` |
| [`net\ip4_output_hinted`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L79) | `err_t ip4_output_hinted ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif_hint * netif_hint )` |
| [`net\ip4_output_if`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L74) | `err_t ip4_output_if ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )` |
| [`net\ip4_output_if_opt`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L83) | `err_t ip4_output_if_opt ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )` |
| [`net\ip4_output_if_opt_src`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L86) | `err_t ip4_output_if_opt_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )` |
| [`net\ip4_output_if_src`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L76) | `err_t ip4_output_if_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )` |
| [`net\ip4_route`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L65) | `struct netif * ip4_route ( const ip4_addr_t * dest )` |
| [`net\ip4_route_src`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L67) | `struct netif * ip4_route_src ( const ip4_addr_t * src , const ip4_addr_t * dest )` |
| [`net\ip4_set_default_multicast_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4.h#L92) | `void ip4_set_default_multicast_netif ( struct netif * default_multicast_netif )` |

#### `lwip/ip4_addr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip4_addr_isbroadcast_u32`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L160) | `u8_t ip4_addr_isbroadcast_u32 ( u32_t addr , const struct netif * netif )` |
| [`net\ip4_addr_netmask_valid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L163) | `u8_t ip4_addr_netmask_valid ( u32_t netmask )` |
| [`net\ip4addr_aton`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L214) | `int ip4addr_aton ( const char * cp , ip4_addr_t * addr )` |
| [`net\ip4addr_ntoa`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L216) | `char * ip4addr_ntoa ( const ip4_addr_t * addr )` |
| [`net\ip4addr_ntoa_r`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L217) | `char * ip4addr_ntoa_r ( const ip4_addr_t * addr , char * buf , int buflen )` |
| [`net\ipaddr_addr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_addr.h#L213) | `u32_t ipaddr_addr ( const char * cp )` |

#### `lwip/ip4_frag.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip4_frag`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_frag.h#L91) | `err_t ip4_frag ( struct pbuf * p , struct netif * netif , const ip4_addr_t * dest )` |
| [`net\ip4_reass`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_frag.h#L72) | `struct pbuf * ip4_reass ( struct pbuf * p )` |
| [`net\ip_reass_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_frag.h#L70) | `void ip_reass_init ( void )` |
| [`net\ip_reass_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip4_frag.h#L71) | `void ip_reass_tmr ( void )` |

#### `lwip/ip6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip6_debug_print`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L81) | `void ip6_debug_print ( struct pbuf * p )` |
| [`net\ip6_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L62) | `err_t ip6_input ( struct pbuf * p , struct netif * inp )` |
| [`net\ip6_options_add_hbh_ra`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L74) | `err_t ip6_options_add_hbh_ra ( struct pbuf * p , u8_t nexth , u8_t value )` |
| [`net\ip6_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L63) | `err_t ip6_output ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth )` |
| [`net\ip6_output_hinted`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L70) | `err_t ip6_output_hinted ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif_hint * netif_hint )` |
| [`net\ip6_output_if`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L65) | `err_t ip6_output_if ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )` |
| [`net\ip6_output_if_src`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L67) | `err_t ip6_output_if_src ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )` |
| [`net\ip6_route`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L60) | `struct netif * ip6_route ( const ip6_addr_t * src , const ip6_addr_t * dest )` |
| [`net\ip6_select_source_address`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6.h#L61) | `const ip_addr_t * ip6_select_source_address ( struct netif * netif , const ip6_addr_t * dest )` |

#### `lwip/ip6_addr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip6addr_aton`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_addr.h#L359) | `int ip6addr_aton ( const char * cp , ip6_addr_t * addr )` |
| [`net\ip6addr_ntoa`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_addr.h#L361) | `char * ip6addr_ntoa ( const ip6_addr_t * addr )` |
| [`net\ip6addr_ntoa_r`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_addr.h#L362) | `char * ip6addr_ntoa_r ( const ip6_addr_t * addr , char * buf , int buflen )` |

#### `lwip/ip6_frag.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ip6_frag`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_frag.h#L145) | `err_t ip6_frag ( struct pbuf * p , struct netif * netif , const ip6_addr_t * dest )` |
| [`net\ip6_reass`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_frag.h#L126) | `struct pbuf * ip6_reass ( struct pbuf * p )` |
| [`net\ip6_reass_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip6_frag.h#L125) | `void ip6_reass_tmr ( void )` |

#### `lwip/ip_addr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ipaddr_aton`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip_addr.h#L265) | `int ipaddr_aton ( const char * cp , ip_addr_t * addr )` |
| [`net\ipaddr_ntoa`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip_addr.h#L263) | `char * ipaddr_ntoa ( const ip_addr_t * addr )` |
| [`net\ipaddr_ntoa_r`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/ip_addr.h#L264) | `char * ipaddr_ntoa_r ( const ip_addr_t * addr , char * buf , int buflen )` |

#### `lwip/mem.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mem_calloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mem.h#L75) | `void * mem_calloc ( mem_size_t count , mem_size_t size )` |
| [`net\mem_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mem.h#L76) | `void mem_free ( void * mem )` |
| [`net\mem_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mem.h#L72) | `void mem_init ( void )` |
| [`net\mem_malloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mem.h#L74) | `void * mem_malloc ( mem_size_t size )` |
| [`net\mem_trim`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mem.h#L73) | `void * mem_trim ( void * mem , mem_size_t size )` |

#### `lwip/memp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\memp_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/memp.h#L149) | `void memp_free ( memp_t type , void * mem )` |
| [`net\memp_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/memp.h#L141) | `void memp_init ( void )` |
| [`net\memp_malloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/memp.h#L147) | `void * memp_malloc ( memp_t type )` |
| [`net\memp_malloc_fn`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/memp.h#L144) | `void * memp_malloc_fn ( memp_t type , const char * file , const int line )` |

#### `lwip/mld6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mld6_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L79) | `void mld6_input ( struct pbuf * p , struct netif * inp )` |
| [`net\mld6_joingroup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L80) | `err_t mld6_joingroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )` |
| [`net\mld6_joingroup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L81) | `err_t mld6_joingroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )` |
| [`net\mld6_leavegroup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L82) | `err_t mld6_leavegroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )` |
| [`net\mld6_leavegroup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L83) | `err_t mld6_leavegroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )` |
| [`net\mld6_lookfor_group`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L78) | `struct mld_group * mld6_lookfor_group ( struct netif * ifp , const ip6_addr_t * addr )` |
| [`net\mld6_report_groups`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L76) | `void mld6_report_groups ( struct netif * netif )` |
| [`net\mld6_stop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L75) | `err_t mld6_stop ( struct netif * netif )` |
| [`net\mld6_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/mld6.h#L77) | `void mld6_tmr ( void )` |

#### `lwip/nd6.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\nd6_adjust_mld_membership`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L80) | `void nd6_adjust_mld_membership ( struct netif * netif , s8_t addr_idx , u8_t new_state )` |
| [`net\nd6_cleanup_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L78) | `void nd6_cleanup_netif ( struct netif * netif )` |
| [`net\nd6_clear_destination_cache`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L71) | `void nd6_clear_destination_cache ( void )` |
| [`net\nd6_find_route`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L72) | `struct netif * nd6_find_route ( const ip6_addr_t * ip6addr )` |
| [`net\nd6_get_destination_mtu`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L74) | `u16_t nd6_get_destination_mtu ( const ip6_addr_t * ip6addr , struct netif * netif )` |
| [`net\nd6_get_next_hop_addr_or_queue`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L73) | `err_t nd6_get_next_hop_addr_or_queue ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr , const u8_t * * hwaddrp )` |
| [`net\nd6_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L70) | `void nd6_input ( struct pbuf * p , struct netif * inp )` |
| [`net\nd6_reachability_hint`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L76) | `void nd6_reachability_hint ( const ip6_addr_t * ip6addr )` |
| [`net\nd6_restart_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L82) | `void nd6_restart_netif ( struct netif * netif )` |
| [`net\nd6_tmr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/nd6.h#L69) | `void nd6_tmr ( void )` |

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
