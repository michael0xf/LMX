# SSH

[Все группы операторов](../operators.ru.md)

Группа: `net\ssh`.

<a id="library-systems-libssh2"></a>
## libssh2

Сессии SSH2 имеют явную настройку блокирующего режима. Сетевое согласование и каналы обслуживаются отдельными операциями.

[Справка библиотеки](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/systems_libssh2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/systems_libssh2.lmx)

### Пример

Переключение новой сессии в неблокирующий режим и чтение флага режима.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libssh2\capi_a6a231b558cfc21e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_session` | A valid newly allocated LIBSSH2\_SESSION after libssh2\_session\_set\_blocking(session,0). |

Условия примера:

- Initialize the library and allocate the session successfully. No socket, handshake or remote host is needed for this accessor.
- The fixture owns the session and frees it through libssh2\_session\_free before ending the library lifecycle.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/systems_libssh2.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libssh2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ssh\libssh2_agent_connect`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1363) | `LIBSSH2_API int libssh2_agent_connect ( LIBSSH2_AGENT * agent )` |
| [`net\ssh\libssh2_agent_disconnect`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1429) | `LIBSSH2_API int libssh2_agent_disconnect ( LIBSSH2_AGENT * agent )` |
| [`net\ssh\libssh2_agent_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1438) | `LIBSSH2_API void libssh2_agent_free ( LIBSSH2_AGENT * agent )` |
| [`net\ssh\libssh2_agent_get_identity`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1388) | `LIBSSH2_API int libssh2_agent_get_identity ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * * store , struct libssh2_agent_publickey * prev )` |
| [`net\ssh\libssh2_agent_get_identity_path`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1457) | `LIBSSH2_API const char * libssh2_agent_get_identity_path ( LIBSSH2_AGENT * agent )` |
| [`net\ssh\libssh2_agent_init`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1353) | `LIBSSH2_API LIBSSH2_AGENT * libssh2_agent_init ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_agent_list_identities`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1373) | `LIBSSH2_API int libssh2_agent_list_identities ( LIBSSH2_AGENT * agent )` |
| [`net\ssh\libssh2_agent_set_identity_path`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1447) | `LIBSSH2_API void libssh2_agent_set_identity_path ( LIBSSH2_AGENT * agent , const char * path )` |
| [`net\ssh\libssh2_agent_sign`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1412) | `LIBSSH2_API int libssh2_agent_sign ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * identity , unsigned char * * sig , size_t * s_len , const unsigned char * data , size_t d_len , const char * method , unsigned int method_len )` |
| [`net\ssh\libssh2_agent_userauth`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1400) | `LIBSSH2_API int libssh2_agent_userauth ( LIBSSH2_AGENT * agent , const char * username , struct libssh2_agent_publickey * identity )` |
| [`net\ssh\libssh2_banner_set`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L666) | `LIBSSH2_DEPRECATED ( 1.4 . 0 , "Use libssh2_session_banner_set()" ) LIBSSH2_API int libssh2_banner_set ( LIBSSH2_SESSION * session , const char * banner )` |
| [`net\ssh\libssh2_base64_decode`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1071) | `LIBSSH2_API int libssh2_base64_decode ( LIBSSH2_SESSION * session , char * * dest , unsigned int * dest_len , const char * src , unsigned int src_len )` |
| [`net\ssh\libssh2_channel_close`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1045) | `LIBSSH2_API int libssh2_channel_close ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_direct_streamlocal_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L856) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_streamlocal_ex ( LIBSSH2_SESSION * session , const char * socket_path , const char * shost , int sport )` |
| [`net\ssh\libssh2_channel_direct_tcpip_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L850) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_tcpip_ex ( LIBSSH2_SESSION * session , const char * host , int port , const char * shost , int sport )` |
| [`net\ssh\libssh2_channel_eof`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1043) | `LIBSSH2_API int libssh2_channel_eof ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_flush_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1028) | `LIBSSH2_API int libssh2_channel_flush_ex ( LIBSSH2_CHANNEL * channel , int streamid )` |
| [`net\ssh\libssh2_channel_forward_accept`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L870) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_forward_accept ( LIBSSH2_LISTENER * listener )` |
| [`net\ssh\libssh2_channel_forward_cancel`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L867) | `LIBSSH2_API int libssh2_channel_forward_cancel ( LIBSSH2_LISTENER * listener )` |
| [`net\ssh\libssh2_channel_forward_listen_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L861) | `LIBSSH2_API LIBSSH2_LISTENER * libssh2_channel_forward_listen_ex ( LIBSSH2_SESSION * session , const char * host , int port , int * bound_port , int queue_maxsize )` |
| [`net\ssh\libssh2_channel_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1047) | `LIBSSH2_API int libssh2_channel_free ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_get_exit_signal`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1035) | `LIBSSH2_API int libssh2_channel_get_exit_signal ( LIBSSH2_CHANNEL * channel , char * * exitsignal , size_t * exitsignal_len , char * * errmsg , size_t * errmsg_len , char * * langtag , size_t * langtag_len )` |
| [`net\ssh\libssh2_channel_get_exit_status`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1034) | `LIBSSH2_API int libssh2_channel_get_exit_status ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_handle_extended_data`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1005) | `LIBSSH2_DEPRECATED ( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) LIBSSH2_API void libssh2_channel_handle_extended_data ( LIBSSH2_CHANNEL * channel , int ignore_mode )` |
| [`net\ssh\libssh2_channel_handle_extended_data2`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1008) | `LIBSSH2_API int libssh2_channel_handle_extended_data2 ( LIBSSH2_CHANNEL * channel , int ignore_mode )` |
| [`net\ssh\libssh2_channel_open_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L839) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_open_ex ( LIBSSH2_SESSION * session , const char * channel_type , unsigned int channel_type_len , unsigned int window_size , unsigned int packet_size , const char * message , unsigned int message_len )` |
| [`net\ssh\libssh2_channel_process_startup`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L922) | `LIBSSH2_API int libssh2_channel_process_startup ( LIBSSH2_CHANNEL * channel , const char * request , unsigned int request_len , const char * message , unsigned int message_len )` |
| [`net\ssh\libssh2_channel_read_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L938) | `LIBSSH2_API ssize_t libssh2_channel_read_ex ( LIBSSH2_CHANNEL * channel , int stream_id , char * buf , size_t buflen )` |
| [`net\ssh\libssh2_channel_receive_window_adjust`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L961) | `LIBSSH2_DEPRECATED ( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) LIBSSH2_API unsigned long libssh2_channel_receive_window_adjust ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force )` |
| [`net\ssh\libssh2_channel_receive_window_adjust2`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L966) | `LIBSSH2_API int libssh2_channel_receive_window_adjust2 ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force , unsigned int * storewindow )` |
| [`net\ssh\libssh2_channel_request_auth_agent`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L883) | `LIBSSH2_API int libssh2_channel_request_auth_agent ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_request_pty_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L885) | `LIBSSH2_API int libssh2_channel_request_pty_ex ( LIBSSH2_CHANNEL * channel , const char * term , unsigned int term_len , const char * modes , unsigned int modes_len , int width , int height , int width_px , int height_px )` |
| [`net\ssh\libssh2_channel_request_pty_size_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L901) | `LIBSSH2_API int libssh2_channel_request_pty_size_ex ( LIBSSH2_CHANNEL * channel , int width , int height , int width_px , int height_px )` |
| [`net\ssh\libssh2_channel_send_eof`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1042) | `LIBSSH2_API int libssh2_channel_send_eof ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_set_blocking`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L992) | `LIBSSH2_API void libssh2_channel_set_blocking ( LIBSSH2_CHANNEL * channel , int blocking )` |
| [`net\ssh\libssh2_channel_setenv_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L872) | `LIBSSH2_API int libssh2_channel_setenv_ex ( LIBSSH2_CHANNEL * channel , const char * varname , unsigned int varname_len , const char * value , unsigned int value_len )` |
| [`net\ssh\libssh2_channel_signal_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L916) | `LIBSSH2_API int libssh2_channel_signal_ex ( LIBSSH2_CHANNEL * channel , const char * signame , size_t signame_len )` |
| [`net\ssh\libssh2_channel_wait_closed`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1046) | `LIBSSH2_API int libssh2_channel_wait_closed ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_wait_eof`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1044) | `LIBSSH2_API int libssh2_channel_wait_eof ( LIBSSH2_CHANNEL * channel )` |
| [`net\ssh\libssh2_channel_window_read_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L952) | `LIBSSH2_API unsigned long libssh2_channel_window_read_ex ( LIBSSH2_CHANNEL * channel , unsigned long * read_avail , unsigned long * window_size_initial )` |
| [`net\ssh\libssh2_channel_window_write_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L983) | `LIBSSH2_API unsigned long libssh2_channel_window_write_ex ( LIBSSH2_CHANNEL * channel , unsigned long * window_size_initial )` |
| [`net\ssh\libssh2_channel_write_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L971) | `LIBSSH2_API ssize_t libssh2_channel_write_ex ( LIBSSH2_CHANNEL * channel , int stream_id , const char * buf , size_t buflen )` |
| [`net\ssh\libssh2_channel_x11_req_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L908) | `LIBSSH2_API int libssh2_channel_x11_req_ex ( LIBSSH2_CHANNEL * channel , int single_connection , const char * auth_proto , const char * auth_cookie , int screen_number )` |
| [`net\ssh\libssh2_crypto_engine`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1088) | `LIBSSH2_API libssh2_crypto_engine_t libssh2_crypto_engine ( void )` |
| [`net\ssh\libssh2_exit`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L621) | `LIBSSH2_API void libssh2_exit ( void )` |
| [`net\ssh\libssh2_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L628) | `LIBSSH2_API void libssh2_free ( LIBSSH2_SESSION * session , void * ptr )` |
| [`net\ssh\libssh2_hostkey_hash`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L684) | `LIBSSH2_API const char * libssh2_hostkey_hash ( LIBSSH2_SESSION * session , int hash_type )` |
| [`net\ssh\libssh2_init`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L614) | `LIBSSH2_API int libssh2_init ( int flags )` |
| [`net\ssh\libssh2_keepalive_config`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1472) | `LIBSSH2_API void libssh2_keepalive_config ( LIBSSH2_SESSION * session , int want_reply , unsigned int interval )` |
| [`net\ssh\libssh2_keepalive_send`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1484) | `LIBSSH2_API int libssh2_keepalive_send ( LIBSSH2_SESSION * session , int * seconds_to_next )` |
| [`net\ssh\libssh2_knownhost_add`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1158) | `LIBSSH2_API int libssh2_knownhost_add ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * store )` |
| [`net\ssh\libssh2_knownhost_addc`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1192) | `LIBSSH2_API int libssh2_knownhost_addc ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , const char * comment , size_t commentlen , int typemask , struct libssh2_knownhost * * store )` |
| [`net\ssh\libssh2_knownhost_check`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1224) | `LIBSSH2_API int libssh2_knownhost_check ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )` |
| [`net\ssh\libssh2_knownhost_checkp`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1232) | `LIBSSH2_API int libssh2_knownhost_checkp ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , int port , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )` |
| [`net\ssh\libssh2_knownhost_del`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1246) | `LIBSSH2_API int libssh2_knownhost_del ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * entry )` |
| [`net\ssh\libssh2_knownhost_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1256) | `LIBSSH2_API void libssh2_knownhost_free ( LIBSSH2_KNOWNHOSTS * hosts )` |
| [`net\ssh\libssh2_knownhost_get`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1332) | `LIBSSH2_API int libssh2_knownhost_get ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * * store , struct libssh2_knownhost * prev )` |
| [`net\ssh\libssh2_knownhost_init`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1110) | `LIBSSH2_API LIBSSH2_KNOWNHOSTS * libssh2_knownhost_init ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_knownhost_readfile`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1284) | `LIBSSH2_API int libssh2_knownhost_readfile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )` |
| [`net\ssh\libssh2_knownhost_readline`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1267) | `LIBSSH2_API int libssh2_knownhost_readline ( LIBSSH2_KNOWNHOSTS * hosts , const char * line , size_t len , int type )` |
| [`net\ssh\libssh2_knownhost_writefile`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1316) | `LIBSSH2_API int libssh2_knownhost_writefile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )` |
| [`net\ssh\libssh2_knownhost_writeline`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1300) | `LIBSSH2_API int libssh2_knownhost_writeline ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * known , char * buffer , size_t buflen , size_t * outlen , int type )` |
| [`net\ssh\libssh2_poll`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L820) | `LIBSSH2_API int libssh2_poll ( LIBSSH2_POLLFD * fds , unsigned int nfds , long timeout )` |
| [`net\ssh\libssh2_poll_channel_read`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L948) | `LIBSSH2_API int libssh2_poll_channel_read ( LIBSSH2_CHANNEL * channel , int extended )` |
| [`net\ssh\libssh2_scp_recv`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1051) | `LIBSSH2_DEPRECATED ( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv ( LIBSSH2_SESSION * session , const char * path , struct stat * sb )` |
| [`net\ssh\libssh2_scp_recv2`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1056) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv2 ( LIBSSH2_SESSION * session , const char * path , libssh2_struct_stat * sb )` |
| [`net\ssh\libssh2_scp_send64`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1064) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send64 ( LIBSSH2_SESSION * session , const char * path , int mode , libssh2_int64_t size , time_t mtime , time_t atime )` |
| [`net\ssh\libssh2_scp_send_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1059) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send_ex ( LIBSSH2_SESSION * session , const char * path , int mode , size_t size , long mtime , long atime )` |
| [`net\ssh\libssh2_session_abstract`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L651) | `LIBSSH2_API void * * libssh2_session_abstract ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_banner_get`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L706) | `LIBSSH2_API const char * libssh2_session_banner_get ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_banner_set`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L662) | `LIBSSH2_API int libssh2_session_banner_set ( LIBSSH2_SESSION * session , const char * banner )` |
| [`net\ssh\libssh2_session_block_directions`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L702) | `LIBSSH2_API int libssh2_session_block_directions ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_callback_set`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L660) | `LIBSSH2_DEPRECATED ( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) LIBSSH2_API void * libssh2_session_callback_set ( LIBSSH2_SESSION * session , int cbtype , void * callback )` |
| [`net\ssh\libssh2_session_callback_set2`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L656) | `LIBSSH2_API libssh2_cb_generic * libssh2_session_callback_set2 ( LIBSSH2_SESSION * session , int cbtype , libssh2_cb_generic * callback )` |
| [`net\ssh\libssh2_session_disconnect_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L674) | `LIBSSH2_API int libssh2_session_disconnect_ex ( LIBSSH2_SESSION * session , int reason , const char * description , const char * lang )` |
| [`net\ssh\libssh2_session_flag`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L704) | `LIBSSH2_API int libssh2_session_flag ( LIBSSH2_SESSION * session , int flag , int value )` |
| [`net\ssh\libssh2_session_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L682) | `LIBSSH2_API int libssh2_session_free ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_get_blocking`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L990) | `LIBSSH2_API int libssh2_session_get_blocking ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_get_read_timeout`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1001) | `LIBSSH2_API long libssh2_session_get_read_timeout ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_get_timeout`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L997) | `LIBSSH2_API long libssh2_session_get_timeout ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_handshake`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L672) | `LIBSSH2_API int libssh2_session_handshake ( LIBSSH2_SESSION * session , libssh2_socket_t sock )` |
| [`net\ssh\libssh2_session_hostkey`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L687) | `LIBSSH2_API const char * libssh2_session_hostkey ( LIBSSH2_SESSION * session , size_t * len , int * type )` |
| [`net\ssh\libssh2_session_init_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L646) | `LIBSSH2_API LIBSSH2_SESSION * libssh2_session_init_ex ( LIBSSH2_ALLOC_FUNC ( ( * my_alloc ) ) , LIBSSH2_FREE_FUNC ( ( * my_free ) ) , LIBSSH2_REALLOC_FUNC ( ( * my_realloc ) ) , void * abstract )` |
| [`net\ssh\libssh2_session_last_errno`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L698) | `LIBSSH2_API int libssh2_session_last_errno ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_session_last_error`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L695) | `LIBSSH2_API int libssh2_session_last_error ( LIBSSH2_SESSION * session , char * * errmsg , int * errmsg_len , int want_buf )` |
| [`net\ssh\libssh2_session_method_pref`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L690) | `LIBSSH2_API int libssh2_session_method_pref ( LIBSSH2_SESSION * session , int method_type , const char * prefs )` |
| [`net\ssh\libssh2_session_methods`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L693) | `LIBSSH2_API const char * libssh2_session_methods ( LIBSSH2_SESSION * session , int method_type )` |
| [`net\ssh\libssh2_session_set_blocking`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L988) | `LIBSSH2_API void libssh2_session_set_blocking ( LIBSSH2_SESSION * session , int blocking )` |
| [`net\ssh\libssh2_session_set_last_error`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L699) | `LIBSSH2_API int libssh2_session_set_last_error ( LIBSSH2_SESSION * session , int errcode , const char * errmsg )` |
| [`net\ssh\libssh2_session_set_read_timeout`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L999) | `LIBSSH2_API void libssh2_session_set_read_timeout ( LIBSSH2_SESSION * session , long timeout )` |
| [`net\ssh\libssh2_session_set_timeout`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L995) | `LIBSSH2_API void libssh2_session_set_timeout ( LIBSSH2_SESSION * session , long timeout )` |
| [`net\ssh\libssh2_session_startup`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L670) | `LIBSSH2_DEPRECATED ( 1.2 . 8 , "Use libssh2_session_handshake()" ) LIBSSH2_API int libssh2_session_startup ( LIBSSH2_SESSION * session , int sock )` |
| [`net\ssh\libssh2_session_supported_algs`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L640) | `LIBSSH2_API int libssh2_session_supported_algs ( LIBSSH2_SESSION * session , int method_type , const char * * * algs )` |
| [`net\ssh\libssh2_sign_sk`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L442) | `int libssh2_sign_sk ( LIBSSH2_SESSION * session , unsigned char * * sig , size_t * sig_len , const unsigned char * data , size_t data_len , void * * abstract )` |
| [`net\ssh\libssh2_trace`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1491) | `LIBSSH2_API int libssh2_trace ( LIBSSH2_SESSION * session , int bitmask )` |
| [`net\ssh\libssh2_trace_sethandler`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1506) | `LIBSSH2_API int libssh2_trace_sethandler ( LIBSSH2_SESSION * session , void * context , libssh2_trace_handler_func callback )` |
| [`net\ssh\libssh2_userauth_authenticated`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L714) | `LIBSSH2_API int libssh2_userauth_authenticated ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_userauth_banner`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L712) | `LIBSSH2_API int libssh2_userauth_banner ( LIBSSH2_SESSION * session , char * * banner )` |
| [`net\ssh\libssh2_userauth_hostbased_fromfile_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L756) | `LIBSSH2_API int libssh2_userauth_hostbased_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase , const char * hostname , unsigned int hostname_len , const char * local_username , unsigned int local_username_len )` |
| [`net\ssh\libssh2_userauth_keyboard_interactive_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L795) | `LIBSSH2_API int libssh2_userauth_keyboard_interactive_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * response_callback ) ) )` |
| [`net\ssh\libssh2_userauth_list`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L709) | `LIBSSH2_API char * libssh2_userauth_list ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len )` |
| [`net\ssh\libssh2_userauth_password_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L717) | `LIBSSH2_API int libssh2_userauth_password_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * password , unsigned int password_len , LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * passwd_change_cb ) ) )` |
| [`net\ssh\libssh2_userauth_publickey`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L747) | `LIBSSH2_API int libssh2_userauth_publickey ( LIBSSH2_SESSION * session , const char * username , const unsigned char * pubkeydata , size_t pubkeydata_len , LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )` |
| [`net\ssh\libssh2_userauth_publickey_fromfile_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L732) | `LIBSSH2_API int libssh2_userauth_publickey_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase )` |
| [`net\ssh\libssh2_userauth_publickey_frommemory`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L779) | `LIBSSH2_API int libssh2_userauth_publickey_frommemory ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const char * publickeyfiledata , size_t publickeyfiledata_len , const char * privatekeyfiledata , size_t privatekeyfiledata_len , const char * passphrase )` |
| [`net\ssh\libssh2_userauth_publickey_sk`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L808) | `LIBSSH2_API int libssh2_userauth_publickey_sk ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const unsigned char * pubkeydata , size_t pubkeydata_len , const char * privatekeydata , size_t privatekeydata_len , const char * passphrase , LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )` |
| [`net\ssh\libssh2_version`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h#L1076) | `LIBSSH2_API const char * libssh2_version ( int req_version_num )` |

#### `libssh2_publickey.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ssh\libssh2_publickey_add_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L90) | `LIBSSH2_API int libssh2_publickey_add_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len , char overwrite , unsigned long num_attrs , const libssh2_publickey_attribute attrs [ ] )` |
| [`net\ssh\libssh2_publickey_init`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L87) | `LIBSSH2_API LIBSSH2_PUBLICKEY * libssh2_publickey_init ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_publickey_list_fetch`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L115) | `LIBSSH2_API int libssh2_publickey_list_fetch ( LIBSSH2_PUBLICKEY * pkey , unsigned long * num_keys , libssh2_publickey_list * * pkey_list )` |
| [`net\ssh\libssh2_publickey_list_free`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L119) | `LIBSSH2_API void libssh2_publickey_list_free ( LIBSSH2_PUBLICKEY * pkey , libssh2_publickey_list * pkey_list )` |
| [`net\ssh\libssh2_publickey_remove_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L104) | `LIBSSH2_API int libssh2_publickey_remove_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len )` |
| [`net\ssh\libssh2_publickey_shutdown`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_publickey.h#L122) | `LIBSSH2_API int libssh2_publickey_shutdown ( LIBSSH2_PUBLICKEY * pkey )` |

#### `libssh2_sftp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\ssh\libssh2_sftp_close_handle`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L271) | `LIBSSH2_API int libssh2_sftp_close_handle ( LIBSSH2_SFTP_HANDLE * handle )` |
| [`net\ssh\libssh2_sftp_fstat_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L283) | `LIBSSH2_API int libssh2_sftp_fstat_ex ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_ATTRIBUTES * attrs , int setstat )` |
| [`net\ssh\libssh2_sftp_fstatvfs`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L321) | `LIBSSH2_API int libssh2_sftp_fstatvfs ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_STATVFS * st )` |
| [`net\ssh\libssh2_sftp_fsync`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L269) | `LIBSSH2_API int libssh2_sftp_fsync ( LIBSSH2_SFTP_HANDLE * handle )` |
| [`net\ssh\libssh2_sftp_get_channel`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L226) | `LIBSSH2_API LIBSSH2_CHANNEL * libssh2_sftp_get_channel ( LIBSSH2_SFTP * sftp )` |
| [`net\ssh\libssh2_sftp_init`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L223) | `LIBSSH2_API LIBSSH2_SFTP * libssh2_sftp_init ( LIBSSH2_SESSION * session )` |
| [`net\ssh\libssh2_sftp_last_error`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L225) | `LIBSSH2_API unsigned long libssh2_sftp_last_error ( LIBSSH2_SFTP * sftp )` |
| [`net\ssh\libssh2_sftp_mkdir_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L329) | `LIBSSH2_API int libssh2_sftp_mkdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , long mode )` |
| [`net\ssh\libssh2_sftp_open_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L230) | `LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len , unsigned long flags , long mode , int open_type )` |
| [`net\ssh\libssh2_sftp_open_ex_r`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L244) | `LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex_r ( LIBSSH2_SFTP * sftp , const char * filename , size_t filename_len , unsigned long flags , long mode , int open_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )` |
| [`net\ssh\libssh2_sftp_posix_rename_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L306) | `LIBSSH2_API int libssh2_sftp_posix_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , size_t srouce_filename_len , const char * dest_filename , size_t dest_filename_len )` |
| [`net\ssh\libssh2_sftp_read`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L255) | `LIBSSH2_API ssize_t libssh2_sftp_read ( LIBSSH2_SFTP_HANDLE * handle , char * buffer , size_t buffer_maxlen )` |
| [`net\ssh\libssh2_sftp_readdir_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L258) | `LIBSSH2_API int libssh2_sftp_readdir_ex ( LIBSSH2_SFTP_HANDLE * handle , \ char * buffer , size_t buffer_maxlen , char * longentry , size_t longentry_maxlen , LIBSSH2_SFTP_ATTRIBUTES * attrs )` |
| [`net\ssh\libssh2_sftp_rename_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L292) | `LIBSSH2_API int libssh2_sftp_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , unsigned int srouce_filename_len , const char * dest_filename , unsigned int dest_filename_len , long flags )` |
| [`net\ssh\libssh2_sftp_rmdir_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L335) | `LIBSSH2_API int libssh2_sftp_rmdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len )` |
| [`net\ssh\libssh2_sftp_seek`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L275) | `LIBSSH2_API void libssh2_sftp_seek ( LIBSSH2_SFTP_HANDLE * handle , size_t offset )` |
| [`net\ssh\libssh2_sftp_seek64`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L276) | `LIBSSH2_API void libssh2_sftp_seek64 ( LIBSSH2_SFTP_HANDLE * handle , libssh2_uint64_t offset )` |
| [`net\ssh\libssh2_sftp_shutdown`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L224) | `LIBSSH2_API int libssh2_sftp_shutdown ( LIBSSH2_SFTP * sftp )` |
| [`net\ssh\libssh2_sftp_stat_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L341) | `LIBSSH2_API int libssh2_sftp_stat_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , int stat_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )` |
| [`net\ssh\libssh2_sftp_statvfs`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L324) | `LIBSSH2_API int libssh2_sftp_statvfs ( LIBSSH2_SFTP * sftp , const char * path , size_t path_len , LIBSSH2_SFTP_STATVFS * st )` |
| [`net\ssh\libssh2_sftp_symlink_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L356) | `LIBSSH2_API int libssh2_sftp_symlink_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , char * target , unsigned int target_len , int link_type )` |
| [`net\ssh\libssh2_sftp_tell`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L280) | `LIBSSH2_API size_t libssh2_sftp_tell ( LIBSSH2_SFTP_HANDLE * handle )` |
| [`net\ssh\libssh2_sftp_tell64`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L281) | `LIBSSH2_API libssh2_uint64_t libssh2_sftp_tell64 ( LIBSSH2_SFTP_HANDLE * handle )` |
| [`net\ssh\libssh2_sftp_unlink_ex`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L315) | `LIBSSH2_API int libssh2_sftp_unlink_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len )` |
| [`net\ssh\libssh2_sftp_write`](../../third_party/lmx_c99_compact/vendor/libssh2/include/libssh2_sftp.h#L267) | `LIBSSH2_API ssize_t libssh2_sftp_write ( LIBSSH2_SFTP_HANDLE * handle , const char * buffer , size_t count )` |

[Все группы операторов](../operators.ru.md)
