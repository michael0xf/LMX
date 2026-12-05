# lwIP — lwip/netbuf.h … lwip/timeouts.h

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

<a id="library-control-extra-lwip"></a>
## lwIP

Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. Операции над адресами не требуют работающего сетевого интерфейса.

[Справка библиотеки](../../docs/core_catalog/bindings/control_extra_lwip.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/control_extra_lwip.lm3) · [Каталог операций](../../docs/core_catalog/catalog/control_extra_lwip.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `lwip/netbuf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\netbuf_alloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L76) | `void * netbuf_alloc ( struct netbuf * buf , u16_t size )` |
| [`net\netbuf_chain`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L80) | `void netbuf_chain ( struct netbuf * head , struct netbuf * tail )` |
| [`net\netbuf_data`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L82) | `err_t netbuf_data ( struct netbuf * buf , void * * dataptr , u16_t * len )` |
| [`net\netbuf_delete`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L75) | `void netbuf_delete ( struct netbuf * buf )` |
| [`net\netbuf_first`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L85) | `void netbuf_first ( struct netbuf * buf )` |
| [`net\netbuf_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L77) | `void netbuf_free ( struct netbuf * buf )` |
| [`net\netbuf_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L74) | `struct netbuf * netbuf_new ( void )` |
| [`net\netbuf_next`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L84) | `s8_t netbuf_next ( struct netbuf * buf )` |
| [`net\netbuf_ref`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netbuf.h#L78) | `err_t netbuf_ref ( struct netbuf * buf , const void * dataptr , u16_t size )` |

#### `lwip/netdb.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_freeaddrinfo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netdb.h#L125) | `void lwip_freeaddrinfo ( struct addrinfo * ai )` |
| [`net\lwip_getaddrinfo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netdb.h#L126) | `int lwip_getaddrinfo ( const char * nodename , const char * servname , const struct addrinfo * hints , struct addrinfo * * res )` |
| [`net\lwip_gethostbyname`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netdb.h#L122) | `struct hostent * lwip_gethostbyname ( const char * name )` |
| [`net\lwip_gethostbyname_r`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netdb.h#L123) | `int lwip_gethostbyname_r ( const char * name , struct hostent * ret , char * buf , size_t buflen , struct hostent * * result , int * h_errnop )` |

#### `lwip/netif.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\netif_add`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L434) | `struct netif * netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )` |
| [`net\netif_add_ext_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L679) | `void netif_add_ext_callback ( netif_ext_callback_t * callback , netif_ext_callback_fn fn )` |
| [`net\netif_add_ip6_address`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L542) | `err_t netif_add_ip6_address ( struct netif * netif , const ip6_addr_t * ip6addr , s8_t * chosen_idx )` |
| [`net\netif_add_noaddr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L431) | `struct netif * netif_add_noaddr ( struct netif * netif , void * state , netif_init_fn init , netif_input_fn input )` |
| [`net\netif_alloc_client_data_id`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L231) | `u8_t netif_alloc_client_data_id ( void )` |
| [`net\netif_create_ip6_linklocal_address`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L541) | `void netif_create_ip6_linklocal_address ( struct netif * netif , u8_t from_mac_48bit )` |
| [`net\netif_find`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L448) | `struct netif * netif_find ( const char * name )` |
| [`net\netif_get_by_index`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L575) | `struct netif * netif_get_by_index ( u8_t idx )` |
| [`net\netif_get_ip6_addr_match`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L540) | `s8_t netif_get_ip6_addr_match ( struct netif * netif , const ip6_addr_t * ip6addr )` |
| [`net\netif_get_loopif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L690) | `struct netif * netif_get_loopif ( void )` |
| [`net\netif_index_to_name`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L574) | `char * netif_index_to_name ( u8_t idx , char * name )` |
| [`net\netif_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L429) | `void netif_init ( void )` |
| [`net\netif_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L529) | `err_t netif_input ( struct pbuf * p , struct netif * inp )` |
| [`net\netif_invoke_ext_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L681) | `void netif_invoke_ext_callback ( struct netif * netif , netif_nsc_reason_t reason , const netif_ext_callback_args_t * args )` |
| [`net\netif_ip6_addr_set`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L536) | `void netif_ip6_addr_set ( struct netif * netif , s8_t addr_idx , const ip6_addr_t * addr6 )` |
| [`net\netif_ip6_addr_set_parts`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L537) | `void netif_ip6_addr_set_parts ( struct netif * netif , s8_t addr_idx , u32_t i0 , u32_t i1 , u32_t i2 , u32_t i3 )` |
| [`net\netif_ip6_addr_set_state`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L539) | `void netif_ip6_addr_set_state ( struct netif * netif , s8_t addr_idx , u8_t state )` |
| [`net\netif_loop_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L522) | `err_t netif_loop_output ( struct netif * netif , struct pbuf * p )` |
| [`net\netif_name_to_index`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L573) | `u8_t netif_name_to_index ( const char * name )` |
| [`net\netif_poll`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L523) | `void netif_poll ( struct netif * netif )` |
| [`net\netif_poll_all`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L525) | `void netif_poll_all ( void )` |
| [`net\netif_remove`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L442) | `void netif_remove ( struct netif * netif )` |
| [`net\netif_remove_ext_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L680) | `void netif_remove_ext_callback ( netif_ext_callback_t * callback )` |
| [`net\netif_set_addr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L437) | `void netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )` |
| [`net\netif_set_default`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L450) | `void netif_set_default ( struct netif * netif )` |
| [`net\netif_set_down`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L475) | `void netif_set_down ( struct netif * netif )` |
| [`net\netif_set_gw`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L455) | `void netif_set_gw ( struct netif * netif , const ip4_addr_t * gw )` |
| [`net\netif_set_ipaddr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L453) | `void netif_set_ipaddr ( struct netif * netif , const ip4_addr_t * ipaddr )` |
| [`net\netif_set_link_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L494) | `void netif_set_link_callback ( struct netif * netif , netif_status_callback_fn link_callback )` |
| [`net\netif_set_link_down`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L489) | `void netif_set_link_down ( struct netif * netif )` |
| [`net\netif_set_link_up`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L488) | `void netif_set_link_up ( struct netif * netif )` |
| [`net\netif_set_netmask`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L454) | `void netif_set_netmask ( struct netif * netif , const ip4_addr_t * netmask )` |
| [`net\netif_set_remove_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L485) | `void netif_set_remove_callback ( struct netif * netif , netif_status_callback_fn remove_callback )` |
| [`net\netif_set_status_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L482) | `void netif_set_status_callback ( struct netif * netif , netif_status_callback_fn status_callback )` |
| [`net\netif_set_up`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netif.h#L474) | `void netif_set_up ( struct netif * netif )` |

#### `lwip/netifapi.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\netifapi_arp_add`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L66) | `err_t netifapi_arp_add ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr , enum netifapi_arp_entry type )` |
| [`net\netifapi_arp_remove`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L68) | `err_t netifapi_arp_remove ( const ip4_addr_t * ipaddr , enum netifapi_arp_entry type )` |
| [`net\netifapi_netif_add`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L71) | `err_t netifapi_netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )` |
| [`net\netifapi_netif_common`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L82) | `err_t netifapi_netif_common ( struct netif * netif , netifapi_void_fn voidfunc , netifapi_errt_fn errtfunc )` |
| [`net\netifapi_netif_index_to_name`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L88) | `err_t netifapi_netif_index_to_name ( u8_t index , char * name )` |
| [`net\netifapi_netif_name_to_index`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L86) | `err_t netifapi_netif_name_to_index ( const char * name , u8_t * index )` |
| [`net\netifapi_netif_set_addr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/netifapi.h#L78) | `err_t netifapi_netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )` |

#### `lwip/pbuf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\pbuf_add_header`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L288) | `u8_t pbuf_add_header ( struct pbuf * p , size_t header_size_increment )` |
| [`net\pbuf_add_header_force`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L289) | `u8_t pbuf_add_header_force ( struct pbuf * p , size_t header_size_increment )` |
| [`net\pbuf_alloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L275) | `struct pbuf * pbuf_alloc ( pbuf_layer l , u16_t length , pbuf_type type )` |
| [`net\pbuf_alloc_reference`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L276) | `struct pbuf * pbuf_alloc_reference ( void * payload , u16_t length , pbuf_type type )` |
| [`net\pbuf_alloced_custom`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L278) | `struct pbuf * pbuf_alloced_custom ( pbuf_layer l , u16_t length , pbuf_type type , struct pbuf_custom * p , void * payload_mem , u16_t payload_mem_len )` |
| [`net\pbuf_cat`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L295) | `void pbuf_cat ( struct pbuf * head , struct pbuf * tail )` |
| [`net\pbuf_chain`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L296) | `void pbuf_chain ( struct pbuf * head , struct pbuf * tail )` |
| [`net\pbuf_clen`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L294) | `u16_t pbuf_clen ( const struct pbuf * p )` |
| [`net\pbuf_clone`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L306) | `struct pbuf * pbuf_clone ( pbuf_layer l , pbuf_type type , struct pbuf * p )` |
| [`net\pbuf_coalesce`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L305) | `struct pbuf * pbuf_coalesce ( struct pbuf * p , pbuf_layer layer )` |
| [`net\pbuf_copy`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L298) | `err_t pbuf_copy ( struct pbuf * p_to , const struct pbuf * p_from )` |
| [`net\pbuf_copy_partial`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L300) | `u16_t pbuf_copy_partial ( const struct pbuf * p , void * dataptr , u16_t len , u16_t offset )` |
| [`net\pbuf_copy_partial_pbuf`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L299) | `err_t pbuf_copy_partial_pbuf ( struct pbuf * p_to , const struct pbuf * p_from , u16_t copy_len , u16_t offset )` |
| [`net\pbuf_dechain`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L297) | `struct pbuf * pbuf_dechain ( struct pbuf * p )` |
| [`net\pbuf_fill_chksum`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L308) | `err_t pbuf_fill_chksum ( struct pbuf * p , u16_t start_offset , const void * dataptr , u16_t len , u16_t * chksum )` |
| [`net\pbuf_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L293) | `u8_t pbuf_free ( struct pbuf * p )` |
| [`net\pbuf_free_header`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L291) | `struct pbuf * pbuf_free_header ( struct pbuf * q , u16_t size )` |
| [`net\pbuf_free_ooseq`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L259) | `void pbuf_free_ooseq ( void )` |
| [`net\pbuf_get_at`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L315) | `u8_t pbuf_get_at ( const struct pbuf * p , u16_t offset )` |
| [`net\pbuf_get_contiguous`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L301) | `void * pbuf_get_contiguous ( const struct pbuf * p , void * buffer , size_t bufsize , u16_t len , u16_t offset )` |
| [`net\pbuf_header`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L286) | `u8_t pbuf_header ( struct pbuf * p , s16_t header_size )` |
| [`net\pbuf_header_force`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L287) | `u8_t pbuf_header_force ( struct pbuf * p , s16_t header_size )` |
| [`net\pbuf_memcmp`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L318) | `u16_t pbuf_memcmp ( const struct pbuf * p , u16_t offset , const void * s2 , u16_t n )` |
| [`net\pbuf_memfind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L319) | `u16_t pbuf_memfind ( const struct pbuf * p , const void * mem , u16_t mem_len , u16_t start_offset )` |
| [`net\pbuf_put_at`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L317) | `void pbuf_put_at ( struct pbuf * p , u16_t offset , u8_t data )` |
| [`net\pbuf_realloc`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L282) | `void pbuf_realloc ( struct pbuf * p , u16_t size )` |
| [`net\pbuf_ref`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L292) | `void pbuf_ref ( struct pbuf * p )` |
| [`net\pbuf_remove_header`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L290) | `u8_t pbuf_remove_header ( struct pbuf * p , size_t header_size )` |
| [`net\pbuf_skip`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L304) | `struct pbuf * pbuf_skip ( struct pbuf * in , u16_t in_offset , u16_t * out_offset )` |
| [`net\pbuf_split_64k`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L312) | `void pbuf_split_64k ( struct pbuf * p , struct pbuf * * rest )` |
| [`net\pbuf_strstr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L320) | `u16_t pbuf_strstr ( const struct pbuf * p , const char * substr )` |
| [`net\pbuf_take`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L302) | `err_t pbuf_take ( struct pbuf * buf , const void * dataptr , u16_t len )` |
| [`net\pbuf_take_at`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L303) | `err_t pbuf_take_at ( struct pbuf * buf , const void * dataptr , u16_t len , u16_t offset )` |
| [`net\pbuf_try_get_at`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/pbuf.h#L316) | `int pbuf_try_get_at ( const struct pbuf * p , u16_t offset )` |

#### `lwip/raw.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\raw_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L107) | `err_t raw_bind ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )` |
| [`net\raw_bind_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L108) | `void raw_bind_netif ( struct raw_pcb * pcb , const struct netif * netif )` |
| [`net\raw_connect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L109) | `err_t raw_connect ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )` |
| [`net\raw_disconnect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L110) | `void raw_disconnect ( struct raw_pcb * pcb )` |
| [`net\raw_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L104) | `struct raw_pcb * raw_new ( u8_t proto )` |
| [`net\raw_new_ip_type`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L105) | `struct raw_pcb * raw_new_ip_type ( u8_t type , u8_t proto )` |
| [`net\raw_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L116) | `void raw_recv ( struct raw_pcb * pcb , raw_recv_fn recv , void * recv_arg )` |
| [`net\raw_remove`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L106) | `void raw_remove ( struct raw_pcb * pcb )` |
| [`net\raw_send`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L114) | `err_t raw_send ( struct raw_pcb * pcb , struct pbuf * p )` |
| [`net\raw_sendto`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L112) | `err_t raw_sendto ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * ipaddr )` |
| [`net\raw_sendto_if_src`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/raw.h#L113) | `err_t raw_sendto_if_src ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , struct netif * netif , const ip_addr_t * src_ip )` |

#### `lwip/sio.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\sio_open`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L61) | Opens a serial device for communication. `sio_fd_t sio_open ( u8_t devnum )` |
| [`net\sio_read`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L99) | Reads from the serial device. `u32_t sio_read ( sio_fd_t fd , u8_t * data , u32_t len )` |
| [`net\sio_read_abort`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L135) | Aborts a blocking sio\_read() call. `void sio_read_abort ( sio_fd_t fd )` |
| [`net\sio_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L84) | Receives a single character from the serial device. `u8_t sio_recv ( sio_fd_t fd )` |
| [`net\sio_send`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L73) | Sends a single character to the serial device. `void sio_send ( u8_t c , sio_fd_t fd )` |
| [`net\sio_tryread`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L112) | Tries to read from the serial device. `u32_t sio_tryread ( sio_fd_t fd , u8_t * data , u32_t len )` |
| [`net\sio_write`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sio.h#L126) | Writes to the serial device. `u32_t sio_write ( sio_fd_t fd , const u8_t * data , u32_t len )` |

#### `lwip/snmp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mib2_add_arp_entry`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L151) | `void mib2_add_arp_entry ( struct netif * ni , ip4_addr_t * ip )` |
| [`net\mib2_add_ip4`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L160) | `void mib2_add_ip4 ( struct netif * ni )` |
| [`net\mib2_add_route_ip4`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L162) | `void mib2_add_route_ip4 ( u8_t dflt , struct netif * ni )` |
| [`net\mib2_netif_added`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L146) | `void mib2_netif_added ( struct netif * ni )` |
| [`net\mib2_netif_removed`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L147) | `void mib2_netif_removed ( struct netif * ni )` |
| [`net\mib2_remove_arp_entry`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L152) | `void mib2_remove_arp_entry ( struct netif * ni , ip4_addr_t * ip )` |
| [`net\mib2_remove_ip4`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L161) | `void mib2_remove_ip4 ( struct netif * ni )` |
| [`net\mib2_remove_route_ip4`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L163) | `void mib2_remove_route_ip4 ( u8_t dflt , struct netif * ni )` |
| [`net\mib2_udp_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L168) | `void mib2_udp_bind ( struct udp_pcb * pcb )` |
| [`net\mib2_udp_unbind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/snmp.h#L169) | `void mib2_udp_unbind ( struct udp_pcb * pcb )` |

#### `lwip/sockets.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\fcntl`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L588) | `int fcntl ( int s , int cmd , ... )` |
| [`net\lwip_accept`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L595) | `int lwip_accept ( int s , struct sockaddr * addr , socklen_t * addrlen )` |
| [`net\lwip_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L596) | `int lwip_bind ( int s , const struct sockaddr * name , socklen_t namelen )` |
| [`net\lwip_close`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L602) | `int lwip_close ( int s )` |
| [`net\lwip_connect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L603) | `int lwip_connect ( int s , const struct sockaddr * name , socklen_t namelen )` |
| [`net\lwip_fcntl`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L626) | `int lwip_fcntl ( int s , int cmd , int val )` |
| [`net\lwip_getpeername`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L598) | `int lwip_getpeername ( int s , struct sockaddr * name , socklen_t * namelen )` |
| [`net\lwip_getsockname`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L599) | `int lwip_getsockname ( int s , struct sockaddr * name , socklen_t * namelen )` |
| [`net\lwip_getsockopt`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L600) | `int lwip_getsockopt ( int s , int level , int optname , void * optval , socklen_t * optlen )` |
| [`net\lwip_inet_ntop`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L627) | `const char * lwip_inet_ntop ( int af , const void * src , char * dst , socklen_t size )` |
| [`net\lwip_inet_pton`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L628) | `int lwip_inet_pton ( int af , const char * src , void * dst )` |
| [`net\lwip_ioctl`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L625) | `int lwip_ioctl ( int s , long cmd , void * argp )` |
| [`net\lwip_listen`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L604) | `int lwip_listen ( int s , int backlog )` |
| [`net\lwip_poll`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L623) | `int lwip_poll ( struct pollfd * fds , nfds_t nfds , int timeout )` |
| [`net\lwip_read`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L606) | `ssize_t lwip_read ( int s , void * mem , size_t len )` |
| [`net\lwip_readv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L607) | `ssize_t lwip_readv ( int s , const struct iovec * iov , int iovcnt )` |
| [`net\lwip_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L605) | `ssize_t lwip_recv ( int s , void * mem , size_t len , int flags )` |
| [`net\lwip_recvfrom`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L608) | `ssize_t lwip_recvfrom ( int s , void * mem , size_t len , int flags , struct sockaddr * from , socklen_t * fromlen )` |
| [`net\lwip_recvmsg`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L610) | `ssize_t lwip_recvmsg ( int s , struct msghdr * message , int flags )` |
| [`net\lwip_select`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L619) | `int lwip_select ( int maxfdp1 , fd_set * readset , fd_set * writeset , fd_set * exceptset , struct timeval * timeout )` |
| [`net\lwip_send`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L611) | `ssize_t lwip_send ( int s , const void * dataptr , size_t size , int flags )` |
| [`net\lwip_sendmsg`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L612) | `ssize_t lwip_sendmsg ( int s , const struct msghdr * message , int flags )` |
| [`net\lwip_sendto`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L613) | `ssize_t lwip_sendto ( int s , const void * dataptr , size_t size , int flags , const struct sockaddr * to , socklen_t tolen )` |
| [`net\lwip_setsockopt`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L601) | `int lwip_setsockopt ( int s , int level , int optname , const void * optval , socklen_t optlen )` |
| [`net\lwip_shutdown`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L597) | `int lwip_shutdown ( int s , int how )` |
| [`net\lwip_socket`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L615) | `int lwip_socket ( int domain , int type , int protocol )` |
| [`net\lwip_socket_thread_cleanup`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L549) | `void lwip_socket_thread_cleanup ( void )` |
| [`net\lwip_socket_thread_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L548) | `void lwip_socket_thread_init ( void )` |
| [`net\lwip_write`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L616) | `ssize_t lwip_write ( int s , const void * dataptr , size_t size )` |
| [`net\lwip_writev`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sockets.h#L617) | `ssize_t lwip_writev ( int s , const struct iovec * iov , int iovcnt )` |

#### `lwip/stats.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\stats_display`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L475) | `void stats_display ( void )` |
| [`net\stats_display_igmp`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L477) | `void stats_display_igmp ( struct stats_igmp * igmp , const char * name )` |
| [`net\stats_display_mem`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L478) | `void stats_display_mem ( struct stats_mem * mem , const char * name )` |
| [`net\stats_display_memp`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L479) | `void stats_display_memp ( struct stats_mem * mem , int index )` |
| [`net\stats_display_proto`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L476) | `void stats_display_proto ( struct stats_proto * proto , const char * name )` |
| [`net\stats_display_sys`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L480) | `void stats_display_sys ( struct stats_sys * sys )` |
| [`net\stats_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/stats.h#L310) | `void stats_init ( void )` |

#### `lwip/sys.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\sys_arch_mbox_fetch`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L336) | Blocks the thread until a message arrives in the mailbox, but does not block the thread longer than "timeout" milliseconds (similar to the sys\_arch\_sem\_wait() function). `u32_t sys_arch_mbox_fetch ( sys_mbox_t * mbox , void * * msg , u32_t timeout )` |
| [`net\sys_arch_mbox_tryfetch`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L355) | This is similar to sys\_arch\_mbox\_fetch, however if a message is not present in the mailbox, it immediately returns with the code SYS\_MBOX\_EMPTY. `u32_t sys_arch_mbox_tryfetch ( sys_mbox_t * mbox , void * * msg )` |
| [`net\sys_arch_protect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L507) | `sys_prot_t sys_arch_protect ( void )` |
| [`net\sys_arch_sem_wait`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L219) | Blocks the thread while waiting for the semaphore to be signaled. `u32_t sys_arch_sem_wait ( sys_sem_t * sem , u32_t timeout )` |
| [`net\sys_arch_unprotect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L508) | `void sys_arch_unprotect ( sys_prot_t pval )` |
| [`net\sys_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L439) | sys\_init() must be called before anything else. `void sys_init ( void )` |
| [`net\sys_jiffies`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L445) | Ticks/jiffies since power up. `u32_t sys_jiffies ( void )` |
| [`net\sys_mbox_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L369) | `void sys_mbox_free ( sys_mbox_t * mbox )` |
| [`net\sys_mbox_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L285) | Creates an empty mailbox for maximum "size" elements. `err_t sys_mbox_new ( sys_mbox_t * mbox , int size )` |
| [`net\sys_mbox_post`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L294) | Post a message to an mbox - may not fail -> blocks if full, only to be used from tasks NOT from ISR! `void sys_mbox_post ( sys_mbox_t * mbox , void * msg )` |
| [`net\sys_mbox_set_invalid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L389) | Invalidate a mailbox so that sys\_mbox\_valid() returns 0. `void sys_mbox_set_invalid ( sys_mbox_t * mbox )` |
| [`net\sys_mbox_trypost`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L304) | Try to post a message to an mbox - may fail if full. `err_t sys_mbox_trypost ( sys_mbox_t * mbox , void * msg )` |
| [`net\sys_mbox_trypost_fromisr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L314) | Try to post a message to an mbox - may fail if full. `err_t sys_mbox_trypost_fromisr ( sys_mbox_t * mbox , void * msg )` |
| [`net\sys_mbox_valid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L379) | Returns 1 if the mailbox is valid, 0 if it is not valid. `int sys_mbox_valid ( sys_mbox_t * mbox )` |
| [`net\sys_msleep`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L266) | Sleep for specified number of ms `void sys_msleep ( u32_t ms )` |
| [`net\sys_mutex_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L155) | `void sys_mutex_free ( sys_mutex_t * mutex )` |
| [`net\sys_mutex_lock`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L143) | Blocks the thread until the mutex can be grabbed. `void sys_mutex_lock ( sys_mutex_t * mutex )` |
| [`net\sys_mutex_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L137) | Create a new mutex. `err_t sys_mutex_new ( sys_mutex_t * mutex )` |
| [`net\sys_mutex_set_invalid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L174) | Invalidate a mutex so that sys\_mutex\_valid() returns 0. `void sys_mutex_set_invalid ( sys_mutex_t * mutex )` |
| [`net\sys_mutex_unlock`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L149) | Releases the mutex previously locked through 'sys\_mutex\_lock()'. `void sys_mutex_unlock ( sys_mutex_t * mutex )` |
| [`net\sys_mutex_valid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L164) | Returns 1 if the mutes is valid, 0 if it is not valid. `int sys_mutex_valid ( sys_mutex_t * mutex )` |
| [`net\sys_now`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L461) | Returns the current time in milliseconds, may be the same as sys\_jiffies or at least based on it. `u32_t sys_now ( void )` |
| [`net\sys_sem_free`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L225) | `void sys_sem_free ( sys_sem_t * sem )` |
| [`net\sys_sem_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L195) | Create a new semaphore Creates a new semaphore. `err_t sys_sem_new ( sys_sem_t * sem , u8_t count )` |
| [`net\sys_sem_set_invalid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L246) | Invalidate a semaphore so that sys\_sem\_valid() returns 0. `void sys_sem_set_invalid ( sys_sem_t * sem )` |
| [`net\sys_sem_signal`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L201) | `void sys_sem_signal ( sys_sem_t * sem )` |
| [`net\sys_sem_valid`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L236) | Returns 1 if the semaphore is valid, 0 if it is not valid. `int sys_sem_valid ( sys_sem_t * sem )` |
| [`net\sys_thread_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/sys.h#L420) | The only thread function: Starts a new thread named "name" with priority "prio" that will begin its execution in the function "thread()". `sys_thread_t sys_thread_new ( const char * name , lwip_thread_fn thread , void * arg , int stacksize , int prio )` |

#### `lwip/tcp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_tcp_event`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L402) | `err_t lwip_tcp_event ( void * arg , struct tcp_pcb * pcb , enum lwip_event , struct pbuf * p , u16_t size , err_t err )` |
| [`net\tcp_abort`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L469) | `void tcp_abort ( struct tcp_pcb * pcb )` |
| [`net\tcp_accept`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L419) | `void tcp_accept ( struct tcp_pcb * pcb , tcp_accept_fn accept )` |
| [`net\tcp_arg`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L414) | `void tcp_arg ( struct tcp_pcb * pcb , void * arg )` |
| [`net\tcp_backlog_accepted`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L449) | `void tcp_backlog_accepted ( struct tcp_pcb * pcb )` |
| [`net\tcp_backlog_delayed`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L448) | `void tcp_backlog_delayed ( struct tcp_pcb * pcb )` |
| [`net\tcp_bind`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L458) | `err_t tcp_bind ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )` |
| [`net\tcp_bind_netif`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L460) | `void tcp_bind_netif ( struct tcp_pcb * pcb , const struct netif * netif )` |
| [`net\tcp_close`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L470) | `err_t tcp_close ( struct tcp_pcb * pcb )` |
| [`net\tcp_connect`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L461) | `err_t tcp_connect ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port , tcp_connected_fn connected )` |
| [`net\tcp_err`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L418) | `void tcp_err ( struct tcp_pcb * pcb , tcp_err_fn err )` |
| [`net\tcp_ext_arg_alloc_id`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L488) | `u8_t tcp_ext_arg_alloc_id ( void )` |
| [`net\tcp_ext_arg_get`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L491) | `void * tcp_ext_arg_get ( const struct tcp_pcb * pcb , u8_t id )` |
| [`net\tcp_ext_arg_set`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L490) | `void tcp_ext_arg_set ( struct tcp_pcb * pcb , u8_t id , void * arg )` |
| [`net\tcp_ext_arg_set_callbacks`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L489) | `void tcp_ext_arg_set_callbacks ( struct tcp_pcb * pcb , u8_t id , const struct tcp_ext_arg_callbacks * const callbacks )` |
| [`net\tcp_listen_with_backlog`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L465) | `struct tcp_pcb * tcp_listen_with_backlog ( struct tcp_pcb * pcb , u8_t backlog )` |
| [`net\tcp_listen_with_backlog_and_err`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L464) | `struct tcp_pcb * tcp_listen_with_backlog_and_err ( struct tcp_pcb * pcb , u8_t backlog , err_t * err )` |
| [`net\tcp_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L411) | `struct tcp_pcb * tcp_new ( void )` |
| [`net\tcp_new_ip_type`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L412) | `struct tcp_pcb * tcp_new_ip_type ( u8_t type )` |
| [`net\tcp_output`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L478) | `err_t tcp_output ( struct tcp_pcb * pcb )` |
| [`net\tcp_poll`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L421) | `void tcp_poll ( struct tcp_pcb * pcb , tcp_poll_fn poll , u8_t interval )` |
| [`net\tcp_recv`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L416) | `void tcp_recv ( struct tcp_pcb * pcb , tcp_recv_fn recv )` |
| [`net\tcp_recved`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L457) | `void tcp_recved ( struct tcp_pcb * pcb , u16_t len )` |
| [`net\tcp_sent`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L417) | `void tcp_sent ( struct tcp_pcb * pcb , tcp_sent_fn sent )` |
| [`net\tcp_setprio`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L476) | `void tcp_setprio ( struct tcp_pcb * pcb , u8_t prio )` |
| [`net\tcp_shutdown`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L471) | `err_t tcp_shutdown ( struct tcp_pcb * pcb , int shut_rx , int shut_tx )` |
| [`net\tcp_tcp_get_tcp_addrinfo`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L480) | `err_t tcp_tcp_get_tcp_addrinfo ( struct tcp_pcb * pcb , int local , ip_addr_t * addr , u16_t * port )` |
| [`net\tcp_write`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcp.h#L473) | `err_t tcp_write ( struct tcp_pcb * pcb , const void * dataptr , u16_t len , u8_t apiflags )` |

#### `lwip/tcpbase.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\tcp_debug_state_str`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpbase.h#L80) | `const char * tcp_debug_state_str ( enum tcp_state s )` |

#### `lwip/tcpip.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\mem_free_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L97) | `err_t mem_free_callback ( void * m )` |
| [`net\pbuf_free_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L96) | `err_t pbuf_free_callback ( struct pbuf * p )` |
| [`net\tcpip_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L83) | `err_t tcpip_callback ( tcpip_callback_fn function , void * ctx )` |
| [`net\tcpip_callback_wait`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L84) | `err_t tcpip_callback_wait ( tcpip_callback_fn function , void * ctx )` |
| [`net\tcpip_callbackmsg_delete`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L91) | `void tcpip_callbackmsg_delete ( struct tcpip_callback_msg * msg )` |
| [`net\tcpip_callbackmsg_new`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L90) | `struct tcpip_callback_msg * tcpip_callbackmsg_new ( tcpip_callback_fn function , void * ctx )` |
| [`net\tcpip_callbackmsg_trycallback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L92) | `err_t tcpip_callbackmsg_trycallback ( struct tcpip_callback_msg * msg )` |
| [`net\tcpip_callbackmsg_trycallback_fromisr`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L93) | `err_t tcpip_callbackmsg_trycallback_fromisr ( struct tcpip_callback_msg * msg )` |
| [`net\tcpip_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L77) | `void tcpip_init ( tcpip_init_done_fn tcpip_init_done , void * arg )` |
| [`net\tcpip_inpkt`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L79) | `err_t tcpip_inpkt ( struct pbuf * p , struct netif * inp , netif_input_fn input_fn )` |
| [`net\tcpip_input`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L80) | `err_t tcpip_input ( struct pbuf * p , struct netif * inp )` |
| [`net\tcpip_thread_poll_one`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L105) | `int tcpip_thread_poll_one ( void )` |
| [`net\tcpip_timeout`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L100) | `err_t tcpip_timeout ( u32_t msecs , sys_timeout_handler h , void * arg )` |
| [`net\tcpip_try_callback`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L82) | `err_t tcpip_try_callback ( tcpip_callback_fn function , void * ctx )` |
| [`net\tcpip_untimeout`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/tcpip.h#L101) | `err_t tcpip_untimeout ( sys_timeout_handler h , void * arg )` |

#### `lwip/timeouts.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\lwip_cyclic_timer`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L119) | `void lwip_cyclic_timer ( void * arg )` |
| [`net\sys_check_timeouts`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L114) | `u32_t sys_check_timeouts ( void )` |
| [`net\sys_restart_timeouts`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L113) | `void sys_restart_timeouts ( void )` |
| [`net\sys_timeout`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L109) | `void sys_timeout ( u32_t msecs , sys_timeout_handler handler , void * arg )` |
| [`net\sys_timeout_debug`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L106) | `void sys_timeout_debug ( u32_t msecs , sys_timeout_handler handler , void * arg , const char * handler_name )` |
| [`net\sys_timeouts_get_next_timeout`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L118) | `struct sys_timeo * * sys_timeouts_get_next_timeout ( void )` |
| [`net\sys_timeouts_init`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L103) | `void sys_timeouts_init ( void )` |
| [`net\sys_timeouts_sleeptime`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L115) | `u32_t sys_timeouts_sleeptime ( void )` |
| [`net\sys_untimeout`](../../third_party/lmx_c99_compact/vendor/lwip/src/include/lwip/timeouts.h#L112) | `void sys_untimeout ( sys_timeout_handler handler , void * arg )` |

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
