# DNS

[Все группы операторов](../operators.ru.md)

Группа: `net\dns`.

<a id="library-network-extra-cares"></a>
## cares

Асинхронные DNS-запросы и преобразования адресов. Пример выполняет только локальный разбор текста.

[Справка библиотеки](../../docs/core_catalog/bindings/network_extra_cares.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/network_extra_cares.lm3) · [Каталог операций](../../docs/core_catalog/catalog/network_extra_cares.lmx)

### Пример

Преобразование 127.0.0.1 в четыре IPv4-байта сетевого порядка [127,0,0,1].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_cares\capi_fff5ee4c01044ed1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `af` | The admitted target-platform value of AF\_INET, obtained from its header/profile rather than assumed to be a portable numeric literal. |
| `src` | NUL-terminated ASCII string "127.0.0.1". |
| `dst` | Writable buffer at least sizeof(struct in\_addr), with alignment appropriate for the admitted IPv4 address representation. |

Условия примера:

- No DNS channel, socket operation or network connection is needed for this conversion.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/network_extra_cares.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `ares.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\dns\ares_cancel`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513) | `CARES_EXTERN void ares_cancel ( ares_channel_t * channel )` |
| [`net\dns\ares_create_query`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_create_query ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen , int max_udp_size )` |
| [`net\dns\ares_destroy`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511) | `CARES_EXTERN void ares_destroy ( ares_channel_t * channel )` |
| [`net\dns\ares_destroy_options`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505) | `CARES_EXTERN void ares_destroy_options ( struct ares_options * options )` |
| [`net\dns\ares_dup`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507) | `CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )` |
| [`net\dns\ares_expand_name`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973) | `CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )` |
| [`net\dns\ares_expand_string`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977) | `CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )` |
| [`net\dns\ares_fds`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )` |
| [`net\dns\ares_free_data`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149) | `CARES_EXTERN void ares_free_data ( void * dataptr )` |
| [`net\dns\ares_free_hostent`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147) | `CARES_EXTERN void ares_free_hostent ( struct hostent * host )` |
| [`net\dns\ares_free_string`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145) | `CARES_EXTERN void ares_free_string ( void * str )` |
| [`net\dns\ares_freeaddrinfo`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556) | `CARES_EXTERN void ares_freeaddrinfo ( struct ares_addrinfo * ai )` |
| [`net\dns\ares_get_servers`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )` |
| [`net\dns\ares_get_servers_csv`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189) | `CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )` |
| [`net\dns\ares_get_servers_ports`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )` |
| [`net\dns\ares_getaddrinfo`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551) | `CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )` |
| [`net\dns\ares_gethostbyaddr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895) | `CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )` |
| [`net\dns\ares_gethostbyname`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )` |
| [`net\dns\ares_gethostbyname_file`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891) | `CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )` |
| [`net\dns\ares_getnameinfo`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899) | `CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )` |
| [`net\dns\ares_getsock`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )` |
| [`net\dns\ares_inet_ntop`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199) | `CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )` |
| [`net\dns\ares_inet_pton`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202) | `CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )` |
| [`net\dns\ares_init`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )` |
| [`net\dns\ares_init_options`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498) | `CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )` |
| [`net\dns\ares_library_android_initialized`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483) | `CARES_EXTERN int ares_library_android_initialized ( void )` |
| [`net\dns\ares_library_cleanup`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491) | `CARES_EXTERN void ares_library_cleanup ( void )` |
| [`net\dns\ares_library_init`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473) | `CARES_EXTERN int ares_library_init ( int flags )` |
| [`net\dns\ares_library_init_android`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482) | `CARES_EXTERN int ares_library_init_android ( jobject connectivity_manager )` |
| [`net\dns\ares_library_init_jvm`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481) | `CARES_EXTERN void ares_library_init_jvm ( JavaVM * jvm )` |
| [`net\dns\ares_library_init_mem`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475) | `CARES_EXTERN int ares_library_init_mem ( int flags , void * ( * amalloc ) ( size_t size ) , void ( * afree ) ( void * ptr ) , void * ( * arealloc ) ( void * ptr , size_t size ) )` |
| [`net\dns\ares_library_initialized`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489) | `CARES_EXTERN int ares_library_initialized ( void )` |
| [`net\dns\ares_mkquery`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_mkquery ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen )` |
| [`net\dns\ares_parse_a_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )` |
| [`net\dns\ares_parse_aaaa_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_aaaa_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addr6ttl * addrttls , int * naddrttls )` |
| [`net\dns\ares_parse_caa_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )` |
| [`net\dns\ares_parse_mx_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )` |
| [`net\dns\ares_parse_naptr_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )` |
| [`net\dns\ares_parse_ns_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )` |
| [`net\dns\ares_parse_ptr_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )` |
| [`net\dns\ares_parse_soa_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )` |
| [`net\dns\ares_parse_srv_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )` |
| [`net\dns\ares_parse_txt_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )` |
| [`net\dns\ares_parse_txt_reply_ext`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )` |
| [`net\dns\ares_parse_uri_reply`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )` |
| [`net\dns\ares_process`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )` |
| [`net\dns\ares_process_fd`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961) | `CARES_EXTERN void ares_process_fd ( ares_channel_t * channel , ares_socket_t read_fd , ares_socket_t write_fd )` |
| [`net\dns\ares_process_fds`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957) | Process events on multiple file descriptors based on the event mask associated with each file descriptor. `CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )` |
| [`net\dns\ares_process_pending_write`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546) | `CARES_EXTERN void ares_process_pending_write ( ares_channel_t * channel )` |
| [`net\dns\ares_query`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void ares_query ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )` |
| [`net\dns\ares_query_dnsrec`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860) | Perform a DNS query with a callback containing the parsed DNS record. `CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )` |
| [`net\dns\ares_queue_active_queries`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231) | Retrieve the total number of active queries pending answers from servers. `CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )` |
| [`net\dns\ares_queue_wait_empty`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1220) | Block until notified that there are no longer any queries in queue, or the specified timeout has expired. `CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )` |
| [`net\dns\ares_reinit`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509) | `CARES_EXTERN ares_status_t ares_reinit ( ares_channel_t * channel )` |
| [`net\dns\ares_save_options`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502) | `CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )` |
| [`net\dns\ares_search`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )` |
| [`net\dns\ares_search_dnsrec`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L882) | Search for a complete DNS message. `CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )` |
| [`net\dns\ares_send`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )` |
| [`net\dns\ares_send_dnsrec`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839) | Send a DNS query as an ares\_dns\_record\_t with a callback containing the parsed DNS record. `CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )` |
| [`net\dns\ares_set_local_dev`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L527) | `CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )` |
| [`net\dns\ares_set_local_ip4`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519) | `CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )` |
| [`net\dns\ares_set_local_ip6`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L523) | `CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )` |
| [`net\dns\ares_set_pending_write_cb`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542) | `CARES_EXTERN void ares_set_pending_write_cb ( ares_channel_t * channel , ares_pending_write_cb callback , void * user_data )` |
| [`net\dns\ares_set_server_state_callback`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538) | `CARES_EXTERN void ares_set_server_state_callback ( ares_channel_t * channel , ares_server_state_callback callback , void * user_data )` |
| [`net\dns\ares_set_servers`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )` |
| [`net\dns\ares_set_servers_csv`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1185) | `CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )` |
| [`net\dns\ares_set_servers_ports`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )` |
| [`net\dns\ares_set_servers_ports_csv`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187) | `CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )` |
| [`net\dns\ares_set_socket_callback`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530) | `CARES_EXTERN void ares_set_socket_callback ( ares_channel_t * channel , ares_sock_create_callback callback , void * user_data )` |
| [`net\dns\ares_set_socket_configure_callback`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534) | `CARES_EXTERN void ares_set_socket_configure_callback ( ares_channel_t * channel , ares_sock_config_callback callback , void * user_data )` |
| [`net\dns\ares_set_socket_functions`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579) | `CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )` |
| [`net\dns\ares_set_socket_functions_ex`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819) | Override the native socket functions for the OS with the provided set. `CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )` |
| [`net\dns\ares_set_sortlist`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548) | `CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )` |
| [`net\dns\ares_strerror`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151) | `CARES_EXTERN const char * ares_strerror ( int code )` |
| [`net\dns\ares_threadsafety`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208) | Whether or not the c-ares library was built with threadsafety `CARES_EXTERN ares_bool_t ares_threadsafety ( void )` |
| [`net\dns\ares_timeout`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914) | `CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )` |
| [`net\dns\ares_version`](../../third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493) | `CARES_EXTERN const char * ares_version ( int * version )` |

#### `ares_dns_record.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\dns\ares_dns_addr_to_ptr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505) | Convert an ip address into the PTR format for in-addr.arpa or in6.arpa `CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )` |
| [`net\dns\ares_dns_class_fromstr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467) | Convert DNS class name as string to ares\_dns\_class\_t `CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )` |
| [`net\dns\ares_dns_class_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438) | String representation of DNS Class `CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )` |
| [`net\dns\ares_dns_opcode_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445) | String representation of DNS OpCode `CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )` |
| [`net\dns\ares_dns_opt_get_datatype`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517) | The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record. `CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )` |
| [`net\dns\ares_dns_opt_get_name`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526) | The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known. `CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )` |
| [`net\dns\ares_dns_parse`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088) | Parse a complete DNS message. `CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )` |
| [`net\dns\ares_dns_pton`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497) | Convert any valid ip address (ipv4 or ipv6) into struct ares\_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16). `CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )` |
| [`net\dns\ares_dns_rcode_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485) | Convert DNS response code as string to from ares\_dns\_rcode\_t `CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )` |
| [`net\dns\ares_dns_rec_type_fromstr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476) | Convert DNS record type as string to ares\_dns\_rec\_type\_t `CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )` |
| [`net\dns\ares_dns_rec_type_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431) | String representation of DNS Record Type `CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )` |
| [`net\dns\ares_dns_record_create`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587) | Create a new DNS record object `CARES_EXTERN ares_status_t ares_dns_record_create ( ares_dns_record_t * * dnsrec , unsigned short id , unsigned short flags , ares_dns_opcode_t opcode , ares_dns_rcode_t rcode )` |
| [`net\dns\ares_dns_record_destroy`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597) | Destroy a DNS record object `CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_duplicate`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111) | Duplicate a complete DNS message. `CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_get_flags`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622) | Get the DNS Record Flags `CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_get_id`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605) | Get the DNS Query ID `CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_get_opcode`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630) | Get the DNS Record OpCode `CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_get_rcode`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638) | Get the DNS Record RCode `CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_query_add`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649) | Add a query to the DNS Record. `CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )` |
| [`net\dns\ares_dns_record_query_cnt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685) | Get the count of queries in the DNS Record `CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )` |
| [`net\dns\ares_dns_record_query_get`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698) | Get the data about the query at the provided index. `CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )` |
| [`net\dns\ares_dns_record_query_set_name`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665) | Replace the question name with a new name. `CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )` |
| [`net\dns\ares_dns_record_query_set_type`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677) | Replace the question type with a different type. `CARES_EXTERN ares_status_t ares_dns_record_query_set_type ( ares_dns_record_t * dnsrec , size_t idx , ares_dns_rec_type_t qtype )` |
| [`net\dns\ares_dns_record_rr_add`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725) | Add a Resource Record to the DNS Record. `CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )` |
| [`net\dns\ares_dns_record_rr_cnt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708) | Get the count of Resource Records in the provided section `CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )` |
| [`net\dns\ares_dns_record_rr_del`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760) | Remove the resource record based on the section and index `CARES_EXTERN ares_status_t ares_dns_record_rr_del ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )` |
| [`net\dns\ares_dns_record_rr_get`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737) | Fetch a writable resource record based on the section and index. `CARES_EXTERN ares_dns_rr_t * ares_dns_record_rr_get ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )` |
| [`net\dns\ares_dns_record_rr_get_const`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749) | Fetch a non-writeable resource record based on the section and index. `CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )` |
| [`net\dns\ares_dns_record_set_id`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613) | Overwrite the DNS query id `CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )` |
| [`net\dns\ares_dns_rr_add_abin`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889) | Add binary array value (ABINP) data for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )` |
| [`net\dns\ares_dns_rr_del_abin`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903) | Delete binary array value (ABINP) data for specified resource record and key by specified index. `CARES_EXTERN ares_status_t ares_dns_rr_del_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx )` |
| [`net\dns\ares_dns_rr_del_opt_byid`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929) | Delete the option for the RR by id `CARES_EXTERN ares_status_t ares_dns_rr_del_opt_byid ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt )` |
| [`net\dns\ares_dns_rr_get_abin`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030) | Retrieve a pointer to the binary array data from the specified index. `CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )` |
| [`net\dns\ares_dns_rr_get_abin_cnt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014) | Retrieve the count of the array of stored binary values. `CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_addr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941) | Retrieve a pointer to the ipv4 address. `CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_addr6`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951) | Retrieve a pointer to the ipv6 address. `CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_bin`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004) | Retrieve a pointer to the binary data. `CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )` |
| [`net\dns\ares_dns_rr_get_class`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784) | Retrieve the resource record class `CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )` |
| [`net\dns\ares_dns_rr_get_keys`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538) | Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type. `CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )` |
| [`net\dns\ares_dns_rr_get_name`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770) | Retrieve the resource record Name/Hostname `CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )` |
| [`net\dns\ares_dns_rr_get_opt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057) | Retrieve the option for the RR by index. `CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )` |
| [`net\dns\ares_dns_rr_get_opt_byid`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073) | Retrieve the option for the RR by the option key/id. `CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )` |
| [`net\dns\ares_dns_rr_get_opt_cnt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040) | Retrieve the number of options stored for the RR. `CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_str`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960) | Retrieve a pointer to the string. `CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_ttl`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791) | Retrieve the resource record TTL `CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )` |
| [`net\dns\ares_dns_rr_get_type`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777) | Retrieve the resource record type `CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )` |
| [`net\dns\ares_dns_rr_get_u16`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980) | Retrieve an 16bit unsigned integer. `CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_u32`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990) | Retrieve an 32bit unsigned integer. `CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_get_u8`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970) | Retrieve an 8bit unsigned integer. `CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_key_datatype`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546) | Retrieve the datatype associated with a Resource Record key. `CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_key_to_rec_type`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554) | Retrieve the DNS Resource Record type associated with a Resource Record key. `CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_key_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452) | String representation of DNS Resource Record Parameter `CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )` |
| [`net\dns\ares_dns_rr_set_addr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801) | Set ipv4 address data type for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )` |
| [`net\dns\ares_dns_rr_set_addr6`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814) | Set ipv6 address data type for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )` |
| [`net\dns\ares_dns_rr_set_bin`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874) | Set binary (BIN or BINP) data for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )` |
| [`net\dns\ares_dns_rr_set_opt`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916) | Set the option for the RR `CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )` |
| [`net\dns\ares_dns_rr_set_str`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825) | Set string data for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )` |
| [`net\dns\ares_dns_rr_set_u16`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849) | Set 16bit unsigned integer for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_u16 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short val )` |
| [`net\dns\ares_dns_rr_set_u32`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861) | Set 32bit unsigned integer for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_u32 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned int val )` |
| [`net\dns\ares_dns_rr_set_u8`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837) | Set 8bit unsigned integer for specified resource record and key. `CARES_EXTERN ares_status_t ares_dns_rr_set_u8 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned char val )` |
| [`net\dns\ares_dns_section_tostr`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459) | String representation of DNS Resource Record section `CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )` |
| [`net\dns\ares_dns_write`](../../third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100) | Write a complete DNS message `CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )` |

[Все группы операторов](../operators.ru.md)
