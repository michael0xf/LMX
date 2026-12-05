# MongoDB C Driver — mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h … mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

<a id="library-databases-mongo-c-driver"></a>
## MongoDB C Driver

Построение BSON-документов и клиентский API MongoDB. BSON-значения и клиентские дескрипторы имеют явных владельцев и требования инициализации.

[Справка библиотеки](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) · [Каталог операций](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_read_prefs_add_tag`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L72) | `MONGOC_EXPORT ( void ) mongoc_read_prefs_add_tag ( mongoc_read_prefs_t * read_prefs , const bson_t * tag )` |
| [`db\document\mongoc_read_prefs_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L54) | `MONGOC_EXPORT ( mongoc_read_prefs_t * ) mongoc_read_prefs_copy ( const mongoc_read_prefs_t * read_prefs ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_read_prefs_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L57) | `MONGOC_EXPORT ( void ) mongoc_read_prefs_destroy ( mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_get_hedge`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L81) | `BSON_DEPRECATED ( "Hedged reads are deprecated in MongoDB 8.0 and will be removed in a future release" ) MONGOC_EXPORT ( const bson_t * ) mongoc_read_prefs_get_hedge ( const mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L75) | `MONGOC_EXPORT ( int64_t ) mongoc_read_prefs_get_max_staleness_seconds ( const mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_get_mode`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L60) | `MONGOC_EXPORT ( mongoc_read_mode_t ) mongoc_read_prefs_get_mode ( const mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_get_tags`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L66) | `MONGOC_EXPORT ( const bson_t * ) mongoc_read_prefs_get_tags ( const mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_is_valid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L87) | `MONGOC_EXPORT ( bool ) mongoc_read_prefs_is_valid ( const mongoc_read_prefs_t * read_prefs )` |
| [`db\document\mongoc_read_prefs_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L51) | `MONGOC_EXPORT ( mongoc_read_prefs_t * ) mongoc_read_prefs_new ( mongoc_read_mode_t read_mode ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_read_prefs_set_hedge`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L84) | `BSON_DEPRECATED ( "Hedged reads are deprecated in MongoDB 8.0 and will be removed in a future release" ) MONGOC_EXPORT ( void ) mongoc_read_prefs_set_hedge ( mongoc_read_prefs_t * read_prefs , const bson_t * hedge )` |
| [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L78) | `MONGOC_EXPORT ( void ) mongoc_read_prefs_set_max_staleness_seconds ( mongoc_read_prefs_t * read_prefs , int64_t max_staleness_seconds )` |
| [`db\document\mongoc_read_prefs_set_mode`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L63) | `MONGOC_EXPORT ( void ) mongoc_read_prefs_set_mode ( mongoc_read_prefs_t * read_prefs , mongoc_read_mode_t mode )` |
| [`db\document\mongoc_read_prefs_set_tags`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L69) | `MONGOC_EXPORT ( void ) mongoc_read_prefs_set_tags ( mongoc_read_prefs_t * read_prefs , const bson_t * tags )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_server_api_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L43) | `MONGOC_EXPORT ( mongoc_server_api_t * ) mongoc_server_api_copy ( const mongoc_server_api_t * api ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_server_api_deprecation_errors`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L52) | `MONGOC_EXPORT ( void ) mongoc_server_api_deprecation_errors ( mongoc_server_api_t * api , bool deprecation_errors )` |
| [`db\document\mongoc_server_api_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L46) | `MONGOC_EXPORT ( void ) mongoc_server_api_destroy ( mongoc_server_api_t * api )` |
| [`db\document\mongoc_server_api_get_deprecation_errors`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L55) | `MONGOC_EXPORT ( const mongoc_optional_t * ) mongoc_server_api_get_deprecation_errors ( const mongoc_server_api_t * api )` |
| [`db\document\mongoc_server_api_get_strict`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L58) | `MONGOC_EXPORT ( const mongoc_optional_t * ) mongoc_server_api_get_strict ( const mongoc_server_api_t * api )` |
| [`db\document\mongoc_server_api_get_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L61) | `MONGOC_EXPORT ( mongoc_server_api_version_t ) mongoc_server_api_get_version ( const mongoc_server_api_t * api )` |
| [`db\document\mongoc_server_api_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L40) | `MONGOC_EXPORT ( mongoc_server_api_t * ) mongoc_server_api_new ( mongoc_server_api_version_t version ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_server_api_strict`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L49) | `MONGOC_EXPORT ( void ) mongoc_server_api_strict ( mongoc_server_api_t * api , bool strict )` |
| [`db\document\mongoc_server_api_version_from_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L37) | `MONGOC_EXPORT ( bool ) mongoc_server_api_version_from_string ( const char * version , mongoc_server_api_version_t * out )` |
| [`db\document\mongoc_server_api_version_to_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-api.h#L34) | `MONGOC_EXPORT ( const char * ) mongoc_server_api_version_to_string ( mongoc_server_api_version_t version )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_server_description_compressor_id`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L57) | `MONGOC_EXPORT ( int32_t ) mongoc_server_description_compressor_id ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L33) | `MONGOC_EXPORT ( void ) mongoc_server_description_destroy ( mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_hello_response`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L54) | `MONGOC_EXPORT ( const bson_t * ) mongoc_server_description_hello_response ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_host`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L42) | `MONGOC_EXPORT ( const mongoc_host_list_t * ) mongoc_server_description_host ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_id`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L39) | `MONGOC_EXPORT ( uint32_t ) mongoc_server_description_id ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_last_update_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L45) | `MONGOC_EXPORT ( int64_t ) mongoc_server_description_last_update_time ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_new_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L36) | `MONGOC_EXPORT ( mongoc_server_description_t * ) mongoc_server_description_new_copy ( const mongoc_server_description_t * description ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_server_description_round_trip_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L48) | `MONGOC_EXPORT ( int64_t ) mongoc_server_description_round_trip_time ( const mongoc_server_description_t * description )` |
| [`db\document\mongoc_server_description_type`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-server-description.h#L51) | `MONGOC_EXPORT ( const char * ) mongoc_server_description_type ( const mongoc_server_description_t * description )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-sleep.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_client_set_usleep_impl`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-sleep.h#L32) | Sets the function to be called to perform sleep during scanning. `MONGOC_EXPORT ( void ) mongoc_client_set_usleep_impl ( mongoc_client_t * client , mongoc_usleep_func_t usleep_func , void * user_data )` |
| [`db\document\mongoc_usleep_default_impl`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-sleep.h#L35) | `MONGOC_EXPORT ( void ) mongoc_usleep_default_impl ( int64_t usec , void * user_data )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_socket_accept`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L63) | `MONGOC_EXPORT ( mongoc_socket_t * ) mongoc_socket_accept ( mongoc_socket_t * sock , int64_t expire_at ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_socket_bind`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L65) | `MONGOC_EXPORT ( int ) mongoc_socket_bind ( mongoc_socket_t * sock , const struct sockaddr * addr , mongoc_socklen_t addrlen )` |
| [`db\document\mongoc_socket_check_closed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L91) | `MONGOC_EXPORT ( bool ) mongoc_socket_check_closed ( mongoc_socket_t * sock )` |
| [`db\document\mongoc_socket_close`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L67) | `MONGOC_EXPORT ( int ) mongoc_socket_close ( mongoc_socket_t * socket )` |
| [`db\document\mongoc_socket_connect`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L69) | `MONGOC_EXPORT ( int ) mongoc_socket_connect ( mongoc_socket_t * sock , const struct sockaddr * addr , mongoc_socklen_t addrlen , int64_t expire_at )` |
| [`db\document\mongoc_socket_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L73) | `MONGOC_EXPORT ( void ) mongoc_socket_destroy ( mongoc_socket_t * sock )` |
| [`db\document\mongoc_socket_errno`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L75) | `MONGOC_EXPORT ( int ) mongoc_socket_errno ( mongoc_socket_t * sock )` |
| [`db\document\mongoc_socket_getnameinfo`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L71) | `MONGOC_EXPORT ( char * ) mongoc_socket_getnameinfo ( mongoc_socket_t * sock ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_socket_getsockname`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L77) | `MONGOC_EXPORT ( int ) mongoc_socket_getsockname ( mongoc_socket_t * sock , struct sockaddr * addr , mongoc_socklen_t * addrlen )` |
| [`db\document\mongoc_socket_inet_ntop`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L93) | `MONGOC_EXPORT ( void ) mongoc_socket_inet_ntop ( struct addrinfo * rp , char * buf , size_t buflen )` |
| [`db\document\mongoc_socket_listen`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L79) | `MONGOC_EXPORT ( int ) mongoc_socket_listen ( mongoc_socket_t * sock , unsigned int backlog )` |
| [`db\document\mongoc_socket_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L81) | `MONGOC_EXPORT ( mongoc_socket_t * ) mongoc_socket_new ( int domain , int type , int protocol ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_socket_poll`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L95) | `MONGOC_EXPORT ( ssize_t ) mongoc_socket_poll ( mongoc_socket_poll_t * sds , size_t nsds , int32_t timeout )` |
| [`db\document\mongoc_socket_recv`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L83) | `MONGOC_EXPORT ( ssize_t ) mongoc_socket_recv ( mongoc_socket_t * sock , void * buf , size_t buflen , int flags , int64_t expire_at )` |
| [`db\document\mongoc_socket_send`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L87) | `MONGOC_EXPORT ( ssize_t ) mongoc_socket_send ( mongoc_socket_t * sock , const void * buf , size_t buflen , int64_t expire_at )` |
| [`db\document\mongoc_socket_sendv`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L89) | `MONGOC_EXPORT ( ssize_t ) mongoc_socket_sendv ( mongoc_socket_t * sock , mongoc_iovec_t * iov , size_t iovcnt , int64_t expire_at )` |
| [`db\document\mongoc_socket_setsockopt`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-socket.h#L85) | `MONGOC_EXPORT ( int ) mongoc_socket_setsockopt ( mongoc_socket_t * sock , int level , int optname , const void * optval , mongoc_socklen_t optlen )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-ssl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_ssl_opt_get_default`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-ssl.h#L46) | `MONGOC_EXPORT ( const mongoc_ssl_opt_t * ) mongoc_ssl_opt_get_default ( void ) BSON_GNUC_PURE` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-buffered.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_buffered_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-buffered.h#L32) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_buffered_new ( mongoc_stream_t * base_stream , size_t buffer_size ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-file.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_file_get_fd`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-file.h#L37) | `MONGOC_EXPORT ( int ) mongoc_stream_file_get_fd ( mongoc_stream_file_t * stream )` |
| [`db\document\mongoc_stream_file_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-file.h#L33) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_file_new ( int fd ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_stream_file_new_for_path`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-file.h#L35) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_file_new_for_path ( const char * path , int flags , int mode ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-gridfs.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_gridfs_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-gridfs.h#L33) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_gridfs_new ( mongoc_gridfs_file_t * file ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-socket.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_socket_get_socket`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-socket.h#L36) | `MONGOC_EXPORT ( mongoc_socket_t * ) mongoc_stream_socket_get_socket ( mongoc_stream_socket_t * stream )` |
| [`db\document\mongoc_stream_socket_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-socket.h#L34) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_socket_new ( mongoc_socket_t * socket ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-openssl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_tls_openssl_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-openssl.h#L30) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_tls_openssl_new ( mongoc_stream_t * base_stream , const char * host , mongoc_ssl_opt_t * opt , int client ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-secure-channel.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_tls_secure_channel_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-secure-channel.h#L33) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_tls_secure_channel_new ( mongoc_stream_t * base_stream , const char * host , mongoc_ssl_opt_t * opt , int client ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-secure-transport.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_tls_secure_transport_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls-secure-transport.h#L33) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_tls_secure_transport_new ( mongoc_stream_t * base_stream , const char * host , mongoc_ssl_opt_t * opt , int client ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_tls_handshake`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls.h#L34) | `MONGOC_EXPORT ( bool ) mongoc_stream_tls_handshake ( mongoc_stream_t * stream , const char * host , int32_t timeout_msec , int * events , bson_error_t * error )` |
| [`db\document\mongoc_stream_tls_handshake_block`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls.h#L38) | `MONGOC_EXPORT ( bool ) mongoc_stream_tls_handshake_block ( mongoc_stream_t * stream , const char * host , int32_t timeout_msec , bson_error_t * error )` |
| [`db\document\mongoc_stream_tls_new_with_hostname`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream-tls.h#L41) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_tls_new_with_hostname ( mongoc_stream_t * base_stream , const char * host , mongoc_ssl_opt_t * opt , int client ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_stream_check_closed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L81) | `MONGOC_EXPORT ( bool ) mongoc_stream_check_closed ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_close`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L62) | `MONGOC_EXPORT ( int ) mongoc_stream_close ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L64) | `MONGOC_EXPORT ( void ) mongoc_stream_destroy ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_failed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L66) | `MONGOC_EXPORT ( void ) mongoc_stream_failed ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_flush`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L68) | `MONGOC_EXPORT ( int ) mongoc_stream_flush ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_get_base_stream`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L58) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_get_base_stream ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_get_tls_stream`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L60) | `MONGOC_EXPORT ( mongoc_stream_t * ) mongoc_stream_get_tls_stream ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_poll`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L96) | Poll a set of streams `MONGOC_EXPORT ( ssize_t ) mongoc_stream_poll ( mongoc_stream_poll_t * streams , size_t nstreams , int32_t timeout_ms )` |
| [`db\document\mongoc_stream_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L77) | `MONGOC_EXPORT ( ssize_t ) mongoc_stream_read ( mongoc_stream_t * stream , void * buf , size_t count , size_t min_bytes , int32_t timeout_msec )` |
| [`db\document\mongoc_stream_readv`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L74) | `MONGOC_EXPORT ( ssize_t ) mongoc_stream_readv ( mongoc_stream_t * stream , mongoc_iovec_t * iov , size_t iovcnt , size_t min_bytes , int32_t timeout_msec )` |
| [`db\document\mongoc_stream_setsockopt`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L79) | `MONGOC_EXPORT ( int ) mongoc_stream_setsockopt ( mongoc_stream_t * stream , int level , int optname , void * optval , mongoc_socklen_t optlen )` |
| [`db\document\mongoc_stream_should_retry`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L85) | `MONGOC_EXPORT ( bool ) mongoc_stream_should_retry ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_timed_out`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L83) | `MONGOC_EXPORT ( bool ) mongoc_stream_timed_out ( mongoc_stream_t * stream )` |
| [`db\document\mongoc_stream_write`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L72) | `MONGOC_EXPORT ( ssize_t ) mongoc_stream_write ( mongoc_stream_t * stream , void * buf , size_t count , int32_t timeout_msec )` |
| [`db\document\mongoc_stream_writev`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-stream.h#L70) | `MONGOC_EXPORT ( ssize_t ) mongoc_stream_writev ( mongoc_stream_t * stream , mongoc_iovec_t * iov , size_t iovcnt , int32_t timeout_msec )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_structured_log_entry_get_component`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L96) | `MONGOC_EXPORT ( mongoc_structured_log_component_t ) mongoc_structured_log_entry_get_component ( const mongoc_structured_log_entry_t * entry )` |
| [`db\document\mongoc_structured_log_entry_get_level`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L93) | `MONGOC_EXPORT ( mongoc_structured_log_level_t ) mongoc_structured_log_entry_get_level ( const mongoc_structured_log_entry_t * entry )` |
| [`db\document\mongoc_structured_log_entry_get_message_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L99) | `MONGOC_EXPORT ( const char * ) mongoc_structured_log_entry_get_message_string ( const mongoc_structured_log_entry_t * entry )` |
| [`db\document\mongoc_structured_log_entry_message_as_bson`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L90) | `MONGOC_EXPORT ( bson_t * ) mongoc_structured_log_entry_message_as_bson ( const mongoc_structured_log_entry_t * entry )` |
| [`db\document\mongoc_structured_log_get_component_name`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L108) | `MONGOC_EXPORT ( const char * ) mongoc_structured_log_get_component_name ( mongoc_structured_log_component_t component )` |
| [`db\document\mongoc_structured_log_get_level_name`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L102) | `MONGOC_EXPORT ( const char * ) mongoc_structured_log_get_level_name ( mongoc_structured_log_level_t level )` |
| [`db\document\mongoc_structured_log_get_named_component`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L111) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_get_named_component ( const char * name , mongoc_structured_log_component_t * out )` |
| [`db\document\mongoc_structured_log_get_named_level`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L105) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_get_named_level ( const char * name , mongoc_structured_log_level_t * out )` |
| [`db\document\mongoc_structured_log_opts_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L57) | `MONGOC_EXPORT ( void ) mongoc_structured_log_opts_destroy ( mongoc_structured_log_opts_t * opts )` |
| [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L81) | `MONGOC_EXPORT ( size_t ) mongoc_structured_log_opts_get_max_document_length ( const mongoc_structured_log_opts_t * opts )` |
| [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L77) | `MONGOC_EXPORT ( mongoc_structured_log_level_t ) mongoc_structured_log_opts_get_max_level_for_component ( const mongoc_structured_log_opts_t * opts , mongoc_structured_log_component_t component )` |
| [`db\document\mongoc_structured_log_opts_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L54) | `MONGOC_EXPORT ( mongoc_structured_log_opts_t * ) mongoc_structured_log_opts_new ( void )` |
| [`db\document\mongoc_structured_log_opts_set_handler`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L60) | `MONGOC_EXPORT ( void ) mongoc_structured_log_opts_set_handler ( mongoc_structured_log_opts_t * opts , mongoc_structured_log_func_t log_func , void * user_data )` |
| [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L87) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_opts_set_max_document_length ( mongoc_structured_log_opts_t * opts , size_t max_document_length )` |
| [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L84) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_opts_set_max_document_length_from_env ( mongoc_structured_log_opts_t * opts )` |
| [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L70) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_opts_set_max_level_for_all_components ( mongoc_structured_log_opts_t * opts , mongoc_structured_log_level_t level )` |
| [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L65) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_opts_set_max_level_for_component ( mongoc_structured_log_opts_t * opts , mongoc_structured_log_component_t component , mongoc_structured_log_level_t level )` |
| [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-structured-log.h#L74) | `MONGOC_EXPORT ( bool ) mongoc_structured_log_opts_set_max_levels_from_env ( mongoc_structured_log_opts_t * opts )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_topology_description_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L34) | `MONGOC_EXPORT ( void ) mongoc_topology_description_destroy ( mongoc_topology_description_t * description )` |
| [`db\document\mongoc_topology_description_get_servers`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L50) | `MONGOC_EXPORT ( mongoc_server_description_t * * ) mongoc_topology_description_get_servers ( const mongoc_topology_description_t * td , size_t * n ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_topology_description_has_readable_server`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L40) | `MONGOC_EXPORT ( bool ) mongoc_topology_description_has_readable_server ( const mongoc_topology_description_t * td , const mongoc_read_prefs_t * prefs )` |
| [`db\document\mongoc_topology_description_has_writable_server`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L44) | `MONGOC_EXPORT ( bool ) mongoc_topology_description_has_writable_server ( const mongoc_topology_description_t * td )` |
| [`db\document\mongoc_topology_description_new_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L37) | `MONGOC_EXPORT ( mongoc_topology_description_t * ) mongoc_topology_description_new_copy ( const mongoc_topology_description_t * description ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_topology_description_type`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-topology-description.h#L47) | `MONGOC_EXPORT ( const char * ) mongoc_topology_description_type ( const mongoc_topology_description_t * td )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_uri_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L96) | `MONGOC_EXPORT ( mongoc_uri_t * ) mongoc_uri_copy ( const mongoc_uri_t * uri ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_uri_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L99) | `MONGOC_EXPORT ( void ) mongoc_uri_destroy ( mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_appname`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L198) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_appname ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_auth_mechanism`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L207) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_auth_mechanism ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_auth_source`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L192) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_auth_source ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_compressors`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L126) | `MONGOC_EXPORT ( const bson_t * ) mongoc_uri_get_compressors ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_credentials`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L189) | `MONGOC_EXPORT ( const bson_t * ) mongoc_uri_get_credentials ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_database`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L120) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_database ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_hosts`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L111) | `MONGOC_EXPORT ( const mongoc_host_list_t * ) mongoc_uri_get_hosts ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_mechanism_properties`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L213) | `MONGOC_EXPORT ( bool ) mongoc_uri_get_mechanism_properties ( const mongoc_uri_t * uri , bson_t * properties )` |
| [`db\document\mongoc_uri_get_option_as_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L159) | `MONGOC_EXPORT ( bool ) mongoc_uri_get_option_as_bool ( const mongoc_uri_t * uri , const char * option , bool fallback )` |
| [`db\document\mongoc_uri_get_option_as_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L153) | `MONGOC_EXPORT ( int32_t ) mongoc_uri_get_option_as_int32 ( const mongoc_uri_t * uri , const char * option , int32_t fallback )` |
| [`db\document\mongoc_uri_get_option_as_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L156) | `MONGOC_EXPORT ( int64_t ) mongoc_uri_get_option_as_int64 ( const mongoc_uri_t * uri , const char * option , int64_t fallback )` |
| [`db\document\mongoc_uri_get_option_as_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L162) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_option_as_utf8 ( const mongoc_uri_t * uri , const char * option , const char * fallback )` |
| [`db\document\mongoc_uri_get_options`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L129) | `MONGOC_EXPORT ( const bson_t * ) mongoc_uri_get_options ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_password`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L132) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_password ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_read_concern`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L237) | `MONGOC_EXPORT ( const mongoc_read_concern_t * ) mongoc_uri_get_read_concern ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_read_prefs_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L225) | `MONGOC_EXPORT ( const mongoc_read_prefs_t * ) mongoc_uri_get_read_prefs_t ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_replica_set`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L177) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_replica_set ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_server_monitoring_mode`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L243) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_server_monitoring_mode ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_srv_hostname`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L114) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_srv_hostname ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_srv_service_name`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L117) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_srv_service_name ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L180) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_string ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_tls`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L219) | `MONGOC_EXPORT ( bool ) mongoc_uri_get_tls ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_username`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L183) | `MONGOC_EXPORT ( const char * ) mongoc_uri_get_username ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_get_write_concern`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L231) | `MONGOC_EXPORT ( const mongoc_write_concern_t * ) mongoc_uri_get_write_concern ( const mongoc_uri_t * uri )` |
| [`db\document\mongoc_uri_has_option`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L138) | `MONGOC_EXPORT ( bool ) mongoc_uri_has_option ( const mongoc_uri_t * uri , const char * key )` |
| [`db\document\mongoc_uri_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L102) | `MONGOC_EXPORT ( mongoc_uri_t * ) mongoc_uri_new ( const char * uri_string ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_uri_new_for_host_port`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L108) | `MONGOC_EXPORT ( mongoc_uri_t * ) mongoc_uri_new_for_host_port ( const char * hostname , uint16_t port ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_uri_new_with_error`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L105) | `MONGOC_EXPORT ( mongoc_uri_t * ) mongoc_uri_new_with_error ( const char * uri_string , bson_error_t * error ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_uri_option_is_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L147) | `MONGOC_EXPORT ( bool ) mongoc_uri_option_is_bool ( const char * key )` |
| [`db\document\mongoc_uri_option_is_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L141) | `MONGOC_EXPORT ( bool ) mongoc_uri_option_is_int32 ( const char * key )` |
| [`db\document\mongoc_uri_option_is_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L144) | `MONGOC_EXPORT ( bool ) mongoc_uri_option_is_int64 ( const char * key )` |
| [`db\document\mongoc_uri_option_is_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L150) | `MONGOC_EXPORT ( bool ) mongoc_uri_option_is_utf8 ( const char * key )` |
| [`db\document\mongoc_uri_set_appname`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L201) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_appname ( mongoc_uri_t * uri , const char * value )` |
| [`db\document\mongoc_uri_set_auth_mechanism`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L210) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_auth_mechanism ( mongoc_uri_t * uri , const char * value )` |
| [`db\document\mongoc_uri_set_auth_source`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L195) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_auth_source ( mongoc_uri_t * uri , const char * value )` |
| [`db\document\mongoc_uri_set_compressors`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L204) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_compressors ( mongoc_uri_t * uri , const char * value )` |
| [`db\document\mongoc_uri_set_database`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L123) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_database ( mongoc_uri_t * uri , const char * database )` |
| [`db\document\mongoc_uri_set_mechanism_properties`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L216) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_mechanism_properties ( mongoc_uri_t * uri , const bson_t * properties )` |
| [`db\document\mongoc_uri_set_option_as_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L171) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_option_as_bool ( mongoc_uri_t * uri , const char * option , bool value )` |
| [`db\document\mongoc_uri_set_option_as_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L165) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_option_as_int32 ( mongoc_uri_t * uri , const char * option , int32_t value )` |
| [`db\document\mongoc_uri_set_option_as_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L168) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_option_as_int64 ( mongoc_uri_t * uri , const char * option , int64_t value )` |
| [`db\document\mongoc_uri_set_option_as_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L174) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_option_as_utf8 ( mongoc_uri_t * uri , const char * option , const char * value )` |
| [`db\document\mongoc_uri_set_password`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L135) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_password ( mongoc_uri_t * uri , const char * password )` |
| [`db\document\mongoc_uri_set_read_concern`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L240) | `MONGOC_EXPORT ( void ) mongoc_uri_set_read_concern ( mongoc_uri_t * uri , const mongoc_read_concern_t * rc )` |
| [`db\document\mongoc_uri_set_read_prefs_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L228) | `MONGOC_EXPORT ( void ) mongoc_uri_set_read_prefs_t ( mongoc_uri_t * uri , const mongoc_read_prefs_t * prefs )` |
| [`db\document\mongoc_uri_set_server_monitoring_mode`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L246) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_server_monitoring_mode ( mongoc_uri_t * uri , const char * value )` |
| [`db\document\mongoc_uri_set_username`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L186) | `MONGOC_EXPORT ( bool ) mongoc_uri_set_username ( mongoc_uri_t * uri , const char * username )` |
| [`db\document\mongoc_uri_set_write_concern`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L234) | `MONGOC_EXPORT ( void ) mongoc_uri_set_write_concern ( mongoc_uri_t * uri , const mongoc_write_concern_t * wc )` |
| [`db\document\mongoc_uri_unescape`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.h#L222) | `MONGOC_EXPORT ( char * ) mongoc_uri_unescape ( const char * escaped_string ) BSON_GNUC_WARN_UNUSED_RESULT` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_check_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h#L38) | `MONGOC_EXPORT ( bool ) mongoc_check_version ( int required_major , int required_minor , int required_micro )` |
| [`db\document\mongoc_get_major_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h#L30) | `BSON_BEGIN_DECLS MONGOC_EXPORT ( int ) mongoc_get_major_version ( void )` |
| [`db\document\mongoc_get_micro_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h#L34) | `MONGOC_EXPORT ( int ) mongoc_get_micro_version ( void )` |
| [`db\document\mongoc_get_minor_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h#L32) | `MONGOC_EXPORT ( int ) mongoc_get_minor_version ( void )` |
| [`db\document\mongoc_get_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-version-functions.h#L36) | `MONGOC_EXPORT ( const char * ) mongoc_get_version ( void )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\mongoc_write_concern_append`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L93) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_append ( mongoc_write_concern_t * write_concern , bson_t * doc )` |
| [`db\document\mongoc_write_concern_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L42) | `MONGOC_EXPORT ( mongoc_write_concern_t * ) mongoc_write_concern_copy ( const mongoc_write_concern_t * write_concern ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_write_concern_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L45) | `MONGOC_EXPORT ( void ) mongoc_write_concern_destroy ( mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_journal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L48) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_get_journal ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_w`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L57) | `MONGOC_EXPORT ( int32_t ) mongoc_write_concern_get_w ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_wmajority`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L81) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_get_wmajority ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_wtag`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L63) | `MONGOC_EXPORT ( const char * ) mongoc_write_concern_get_wtag ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_wtimeout`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L69) | `MONGOC_EXPORT ( int32_t ) mongoc_write_concern_get_wtimeout ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L72) | `MONGOC_EXPORT ( int64_t ) mongoc_write_concern_get_wtimeout_int64 ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_is_acknowledged`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L87) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_is_acknowledged ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_is_default`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L96) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_is_default ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_is_valid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L90) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_is_valid ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_journal_is_set`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L51) | `MONGOC_EXPORT ( bool ) mongoc_write_concern_journal_is_set ( const mongoc_write_concern_t * write_concern )` |
| [`db\document\mongoc_write_concern_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L39) | `MONGOC_EXPORT ( mongoc_write_concern_t * ) mongoc_write_concern_new ( void ) BSON_GNUC_WARN_UNUSED_RESULT` |
| [`db\document\mongoc_write_concern_set_journal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L54) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_journal ( mongoc_write_concern_t * write_concern , bool journal )` |
| [`db\document\mongoc_write_concern_set_w`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L60) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_w ( mongoc_write_concern_t * write_concern , int32_t w )` |
| [`db\document\mongoc_write_concern_set_wmajority`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L84) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_wmajority ( mongoc_write_concern_t * write_concern , int32_t wtimeout_msec )` |
| [`db\document\mongoc_write_concern_set_wtag`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L66) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_wtag ( mongoc_write_concern_t * write_concern , const char * tag )` |
| [`db\document\mongoc_write_concern_set_wtimeout`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L75) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_wtimeout ( mongoc_write_concern_t * write_concern , int32_t wtimeout_msec )` |
| [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-write-concern.h#L78) | `MONGOC_EXPORT ( void ) mongoc_write_concern_set_wtimeout_int64 ( mongoc_write_concern_t * write_concern , int64_t wtimeout_msec )` |

#### `mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\gcp_access_token_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L89) | Destroy and zero-fill GCP service account token `void gcp_access_token_destroy ( gcp_service_account_token * token )` |
| [`db\document\gcp_access_token_from_gcp_server`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L126) | Attempt to obtain a new GCP service account token from a GCP metadata server. `bool gcp_access_token_from_gcp_server ( gcp_service_account_token * out , const char * opt_host , int opt_port , const char * opt_extra_headers , bson_error_t * error )` |
| [`db\document\gcp_access_token_try_parse_from_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L106) | Try to parse a GCP access token from the metadata server JSON response `bool gcp_access_token_try_parse_from_json ( gcp_service_account_token * out , const char * json , int len , bson_error_t * error )` |
| [`db\document\gcp_identity_token_from_gcp_server`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L146) | Like gcp\_access\_token\_from\_gcp\_server, but requests an identity token. `bool gcp_identity_token_from_gcp_server ( gcp_service_account_token * out , const char * audience , mlib_timer opt_timer , bson_error_t * error )` |
| [`db\document\gcp_request_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L81) | Destroy an GCP request created with gcp\_request\_init() `void gcp_request_destroy ( gcp_request * req )` |
| [`db\document\gcp_request_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/service-gcp.h#L67) | Initialize a new GCP HTTP request `bool gcp_request_init ( gcp_request * req , const char * metadata_path , const char * opt_audience , const char * const opt_host , int opt_port , const char * const opt_extra_headers )` |

#### `mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\document\utf8proc_NFC`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L784) | `UTF8PROC_DLLEXPORT utf8proc_uint8_t * utf8proc_NFC ( const utf8proc_uint8_t * str )` |
| [`db\document\utf8proc_NFD`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L782) | `UTF8PROC_DLLEXPORT utf8proc_uint8_t * utf8proc_NFD ( const utf8proc_uint8_t * str )` |
| [`db\document\utf8proc_NFKC`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L788) | NFKC normalization (UTF8PROC\_COMPOSE and UTF8PROC\_COMPAT). `UTF8PROC_DLLEXPORT utf8proc_uint8_t * utf8proc_NFKC ( const utf8proc_uint8_t * str )` |
| [`db\document\utf8proc_NFKC_Casefold`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L793) | NFKC\_Casefold normalization (UTF8PROC\_COMPOSE and UTF8PROC\_COMPAT and UTF8PROC\_CASEFOLD and UTF8PROC\_IGNORE). `UTF8PROC_DLLEXPORT utf8proc_uint8_t * utf8proc_NFKC_Casefold ( const utf8proc_uint8_t * str )` |
| [`db\document\utf8proc_NFKD`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L786) | NFKD normalization (UTF8PROC\_DECOMPOSE and UTF8PROC\_COMPAT). `UTF8PROC_DLLEXPORT utf8proc_uint8_t * utf8proc_NFKD ( const utf8proc_uint8_t * str )` |
| [`db\document\utf8proc_category`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L727) | `UTF8PROC_DLLEXPORT utf8proc_category_t utf8proc_category ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_category_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L733) | `UTF8PROC_DLLEXPORT const char * utf8proc_category_string ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_charwidth`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L713) | Given a codepoint, return a character width analogous to \`wcwidth(codepoint)\`, except that a width of 0 is returned for non-printable codepoints instead of -1 as in \`wcwidth\`. `UTF8PROC_DLLEXPORT int utf8proc_charwidth ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_charwidth_ambiguous`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L721) | Given a codepoint, return whether it has East Asian width class A (Ambiguous) `UTF8PROC_DLLEXPORT utf8proc_bool utf8proc_charwidth_ambiguous ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_codepoint_valid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L489) | Check if a codepoint is valid (regardless of whether it has been assigned a value by the current Unicode standard). `UTF8PROC_DLLEXPORT utf8proc_bool utf8proc_codepoint_valid ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_decompose`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L572) | The same as utf8proc\_decompose\_char(), but acts on a whole UTF-8 string and orders the decomposed sequences correctly. `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_decompose ( const utf8proc_uint8_t * str , utf8proc_ssize_t strlen , utf8proc_int32_t * buffer , utf8proc_ssize_t bufsize , utf8proc_option_t options )` |
| [`db\document\utf8proc_decompose_char`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L550) | Decompose a codepoint into an array of codepoints. `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_decompose_char ( utf8proc_int32_t codepoint , utf8proc_int32_t * dst , utf8proc_ssize_t bufsize , utf8proc_option_t options , int * last_boundclass )` |
| [`db\document\utf8proc_decompose_custom`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L583) | The same as utf8proc\_decompose(), but also takes a \`custom\_func\` mapping function that is called on each codepoint in \`str\` before any other transformations (along with a \`custom\_data\` pointer that is passed through to \`custom\_func\`). `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_decompose_custom ( const utf8proc_uint8_t * str , utf8proc_ssize_t strlen , utf8proc_int32_t * buffer , utf8proc_ssize_t bufsize , utf8proc_option_t options , utf8proc_custom_func custom_func , void * custom_data )` |
| [`db\document\utf8proc_encode_char`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L500) | Encodes the codepoint as an UTF-8 string in the byte array pointed to by \`dst\`. `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_encode_char ( utf8proc_int32_t codepoint , utf8proc_uint8_t * dst )` |
| [`db\document\utf8proc_errmsg`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L469) | `UTF8PROC_DLLEXPORT const char * utf8proc_errmsg ( utf8proc_ssize_t errcode )` |
| [`db\document\utf8proc_get_property`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L514) | Look up the properties for a given codepoint. `UTF8PROC_DLLEXPORT const utf8proc_property_t * utf8proc_get_property ( utf8proc_int32_t codepoint )` |
| [`db\document\utf8proc_grapheme_break`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L668) | Same as utf8proc\_grapheme\_break\_stateful(), except without support for the Unicode 9 additions to the algorithm. `UTF8PROC_DLLEXPORT utf8proc_bool utf8proc_grapheme_break ( utf8proc_int32_t codepoint1 , utf8proc_int32_t codepoint2 )` |
| [`db\document\utf8proc_grapheme_break_stateful`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L661) | Given a pair of consecutive codepoints, return whether a grapheme break is permitted between them (as defined by the extended grapheme clusters in UAX#29). `UTF8PROC_DLLEXPORT utf8proc_bool utf8proc_grapheme_break_stateful ( utf8proc_int32_t codepoint1 , utf8proc_int32_t codepoint2 , utf8proc_int32_t * state )` |
| [`db\document\utf8proc_islower`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L697) | Given a codepoint \`c\`, return \`1\` if the codepoint corresponds to a lower-case character and \`0\` otherwise. `UTF8PROC_DLLEXPORT int utf8proc_islower ( utf8proc_int32_t c )` |
| [`db\document\utf8proc_isupper`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L703) | Given a codepoint \`c\`, return \`1\` if the codepoint corresponds to an upper-case character and \`0\` otherwise. `UTF8PROC_DLLEXPORT int utf8proc_isupper ( utf8proc_int32_t c )` |
| [`db\document\utf8proc_iterate`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L481) | Reads a single codepoint from the UTF-8 sequence being pointed to by \`str\`. `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_iterate ( const utf8proc_uint8_t * str , utf8proc_ssize_t strlen , utf8proc_int32_t * codepoint_ref )` |
| [`db\document\utf8proc_map`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L758) | Maps the given UTF-8 string pointed to by \`str\` to a new UTF-8 string, allocated dynamically by \`malloc\` and returned via \`dstptr\`. `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_map ( const utf8proc_uint8_t * str , utf8proc_ssize_t strlen , utf8proc_uint8_t * * dstptr , utf8proc_option_t options )` |
| [`db\document\utf8proc_map_custom`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L768) | Like utf8proc\_map(), but also takes a \`custom\_func\` mapping function that is called on each codepoint in \`str\` before any other transformations (along with a \`custom\_data\` pointer that is passed through to \`custom\_func\`). `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_map_custom ( const utf8proc_uint8_t * str , utf8proc_ssize_t strlen , utf8proc_uint8_t * * dstptr , utf8proc_option_t options , utf8proc_custom_func custom_func , void * custom_data )` |
| [`db\document\utf8proc_normalize_utf32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L612) | Normalizes the sequence of \`length\` codepoints pointed to by \`buffer\` in-place (i.e., the result is also stored in \`buffer\`). `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_normalize_utf32 ( utf8proc_int32_t * buffer , utf8proc_ssize_t length , utf8proc_option_t options )` |
| [`db\document\utf8proc_reencode`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L642) | Reencodes the sequence of \`length\` codepoints pointed to by \`buffer\` UTF-8 data in-place (i.e., the result is also stored in \`buffer\`). `UTF8PROC_DLLEXPORT utf8proc_ssize_t utf8proc_reencode ( utf8proc_int32_t * buffer , utf8proc_ssize_t length , utf8proc_option_t options )` |
| [`db\document\utf8proc_tolower`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L677) | Given a codepoint \`c\`, return the codepoint of the corresponding lower-case character, if any; otherwise (if there is no lower-case variant, or if \`c\` is not a valid codepoint) return \`c\`. `UTF8PROC_DLLEXPORT utf8proc_int32_t utf8proc_tolower ( utf8proc_int32_t c )` |
| [`db\document\utf8proc_totitle`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L691) | Given a codepoint \`c\`, return the codepoint of the corresponding title-case character, if any; otherwise (if there is no title-case variant, or if \`c\` is not a valid codepoint) return \`c\`. `UTF8PROC_DLLEXPORT utf8proc_int32_t utf8proc_totitle ( utf8proc_int32_t c )` |
| [`db\document\utf8proc_toupper`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L684) | Given a codepoint \`c\`, return the codepoint of the corresponding upper-case character, if any; otherwise (if there is no upper-case variant, or if \`c\` is not a valid codepoint) return \`c\`. `UTF8PROC_DLLEXPORT utf8proc_int32_t utf8proc_toupper ( utf8proc_int32_t c )` |
| [`db\document\utf8proc_unicode_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L463) | `UTF8PROC_DLLEXPORT const char * utf8proc_unicode_version ( void )` |
| [`db\document\utf8proc_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/utf8proc-2.11.3/utf8proc.h#L458) | `UTF8PROC_DLLEXPORT const char * utf8proc_version ( void )` |

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
