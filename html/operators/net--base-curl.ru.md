# curl

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Группа: `net`.

<a id="library-base-curl"></a>
## curl

Передача по URL, вспомогательные операции протоколов и дескрипторы easy/multi. Дескрипторы и выделенная память имеют соответствующие функции освобождения; callbacks заимствуют хранилище пользователя.

[Справка библиотеки](../../docs/core_catalog/bindings/base_curl.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_curl.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_curl.lmx)

### Пример

Сравнение двух ASCII-имён протоколов без учёта регистра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_curl\capi_24a6fc47304e058f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `s1` | `"HTTP"` — A zero-terminated ASCII string. |
| `s2` | `"http"` — The same letters with different case. |

Условия примера:

- Use the pinned compatibility symbol; curl\_strequal is deprecated for future removal in the local public header. No network transfer is performed.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/base_curl.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `curl/curl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_easy_escape`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2728) | `CURL_EXTERN char * curl_easy_escape ( CURL * curl , const char * string , int length )` |
| [`net\curl_easy_pause`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3282) | `CURL_EXTERN CURLcode curl_easy_pause ( CURL * curl , int action )` |
| [`net\curl_easy_ssls_export`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3332) | `CURL_EXTERN CURLcode curl_easy_ssls_export ( CURL * curl , curl_ssls_export_cb * export_fn , void * userptr )` |
| [`net\curl_easy_ssls_import`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3301) | `CURL_EXTERN CURLcode curl_easy_ssls_import ( CURL * curl , const char * session_key , const unsigned char * shmac , size_t shmac_len , const unsigned char * sdata , size_t sdata_len )` |
| [`net\curl_easy_strerror`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3260) | `CURL_EXTERN const char * curl_easy_strerror ( CURLcode error )` |
| [`net\curl_easy_unescape`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2747) | `CURL_EXTERN char * curl_easy_unescape ( CURL * curl , const char * string , int inlength , int * outlength )` |
| [`net\curl_escape`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2733) | `CURL_EXTERN char * curl_escape ( const char * string , int length )` |
| [`net\curl_formadd`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2662) | `CURL_EXTERN CURLFORMcode CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_init()" ) curl_formadd ( struct curl_httppost * * httppost , struct curl_httppost * * last_post , ... )` |
| [`net\curl_formfree`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2698) | `CURL_EXTERN void CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_free()" ) curl_formfree ( struct curl_httppost * form )` |
| [`net\curl_formget`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2688) | `CURL_EXTERN int CURL_DEPRECATED ( 7.56 . 0 , "" ) curl_formget ( struct curl_httppost * form , void * arg , curl_formget_callback append )` |
| [`net\curl_free`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2764) | `CURL_EXTERN void curl_free ( void * p )` |
| [`net\curl_getdate`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2899) | `CURL_EXTERN time_t curl_getdate ( const char * p , const time_t * unused )` |
| [`net\curl_getenv`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2708) | `CURL_EXTERN char * curl_getenv ( const char * variable )` |
| [`net\curl_global_cleanup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2807) | `CURL_EXTERN void curl_global_cleanup ( void )` |
| [`net\curl_global_init`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2777) | `CURL_EXTERN CURLcode curl_global_init ( long flags )` |
| [`net\curl_global_init_mem`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2792) | `CURL_EXTERN CURLcode curl_global_init_mem ( long flags , curl_malloc_callback m , curl_free_callback f , curl_realloc_callback r , curl_strdup_callback s , curl_calloc_callback c )` |
| [`net\curl_global_sslset`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2867) | `CURL_EXTERN CURLsslset curl_global_sslset ( curl_sslbackend id , const char * name , const curl_ssl_backend * * * avail )` |
| [`net\curl_global_trace`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2820) | `CURL_EXTERN CURLcode curl_global_trace ( const char * config )` |
| [`net\curl_mime_addpart`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2490) | `CURL_EXTERN curl_mimepart * curl_mime_addpart ( curl_mime * mime )` |
| [`net\curl_mime_data`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2537) | `CURL_EXTERN CURLcode curl_mime_data ( curl_mimepart * part , const char * data , size_t datasize )` |
| [`net\curl_mime_data_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2557) | `CURL_EXTERN CURLcode curl_mime_data_cb ( curl_mimepart * part , curl_off_t datasize , curl_read_callback readfunc , curl_seek_callback seekfunc , curl_free_callback freefunc , void * arg )` |
| [`net\curl_mime_encoder`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2527) | `CURL_EXTERN CURLcode curl_mime_encoder ( curl_mimepart * part , const char * encoding )` |
| [`net\curl_mime_filedata`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2547) | `CURL_EXTERN CURLcode curl_mime_filedata ( curl_mimepart * part , const char * filename )` |
| [`net\curl_mime_filename`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2508) | `CURL_EXTERN CURLcode curl_mime_filename ( curl_mimepart * part , const char * filename )` |
| [`net\curl_mime_free`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2480) | `CURL_EXTERN void curl_mime_free ( curl_mime * mime )` |
| [`net\curl_mime_headers`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2580) | `CURL_EXTERN CURLcode curl_mime_headers ( curl_mimepart * part , struct curl_slist * headers , int take_ownership )` |
| [`net\curl_mime_init`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2471) | `CURL_EXTERN curl_mime * curl_mime_init ( CURL * easy )` |
| [`net\curl_mime_name`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2499) | `CURL_EXTERN CURLcode curl_mime_name ( curl_mimepart * part , const char * name )` |
| [`net\curl_mime_subparts`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2571) | `CURL_EXTERN CURLcode curl_mime_subparts ( curl_mimepart * part , curl_mime * subparts )` |
| [`net\curl_mime_type`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2518) | `CURL_EXTERN CURLcode curl_mime_type ( curl_mimepart * part , const char * mimetype )` |
| [`net\curl_share_cleanup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3111) | `CURL_EXTERN CURLSHcode curl_share_cleanup ( CURLSH * sh )` |
| [`net\curl_share_init`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3109) | `CURL_EXTERN CURLSH * curl_share_init ( void )` |
| [`net\curl_share_setopt`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3110) | `CURL_EXTERN CURLSHcode curl_share_setopt ( CURLSH * sh , CURLSHoption option , ... )` |
| [`net\curl_share_strerror`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3271) | `CURL_EXTERN const char * curl_share_strerror ( CURLSHcode error )` |
| [`net\curl_slist_append`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2878) | `CURL_EXTERN struct curl_slist * curl_slist_append ( struct curl_slist * list , const char * data )` |
| [`net\curl_slist_free_all`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2888) | `CURL_EXTERN void curl_slist_free_all ( struct curl_slist * list )` |
| [`net\curl_strequal`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2453) | `CURL_EXTERN int curl_strequal ( const char * s1 , const char * s2 )` |
| [`net\curl_strnequal`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2454) | `CURL_EXTERN int curl_strnequal ( const char * s1 , const char * s2 , size_t n )` |
| [`net\curl_unescape`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2753) | `CURL_EXTERN char * curl_unescape ( const char * string , int length )` |
| [`net\curl_version`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2717) | `CURL_EXTERN char * curl_version ( void )` |
| [`net\curl_version_info`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3249) | `CURL_EXTERN curl_version_info_data * curl_version_info ( CURLversion stamp )` |

#### `curl/easy.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_easy_cleanup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L44) | `CURL_EXTERN void curl_easy_cleanup ( CURL * curl )` |
| [`net\curl_easy_duphandle`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L73) | `CURL_EXTERN CURL * curl_easy_duphandle ( CURL * curl )` |
| [`net\curl_easy_getinfo`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L59) | `CURL_EXTERN CURLcode curl_easy_getinfo ( CURL * curl , CURLINFO info , ... )` |
| [`net\curl_easy_init`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L41) | `CURL_EXTERN CURL * curl_easy_init ( void )` |
| [`net\curl_easy_perform`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L43) | `CURL_EXTERN CURLcode curl_easy_perform ( CURL * curl )` |
| [`net\curl_easy_recv`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L96) | `CURL_EXTERN CURLcode curl_easy_recv ( CURL * curl , void * buffer , size_t buflen , size_t * n )` |
| [`net\curl_easy_reset`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L86) | `CURL_EXTERN void curl_easy_reset ( CURL * curl )` |
| [`net\curl_easy_send`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L107) | `CURL_EXTERN CURLcode curl_easy_send ( CURL * curl , const void * buffer , size_t buflen , size_t * n )` |
| [`net\curl_easy_setopt`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L42) | `CURL_EXTERN CURLcode curl_easy_setopt ( CURL * curl , CURLoption option , ... )` |
| [`net\curl_easy_upkeep`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L117) | `CURL_EXTERN CURLcode curl_easy_upkeep ( CURL * curl )` |

#### `curl/header.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_easy_header`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L58) | `CURL_EXTERN CURLHcode curl_easy_header ( CURL * curl , const char * name , size_t nameindex , unsigned int origin , int request , struct curl_header * * hout )` |
| [`net\curl_easy_nextheader`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L65) | `CURL_EXTERN struct curl_header * curl_easy_nextheader ( CURL * curl , unsigned int origin , int request , struct curl_header * prev )` |

#### `curl/mprintf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_maprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L74) | `CURL_EXTERN char * curl_maprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )` |
| [`net\curl_mfprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L58) | `CURL_EXTERN int curl_mfprintf ( FILE * fd , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )` |
| [`net\curl_mprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L56) | `CURL_EXTERN int curl_mprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )` |
| [`net\curl_msnprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L62) | `CURL_EXTERN int curl_msnprintf ( char * buffer , size_t maxlength , const char * format , ... ) CURL_TEMP_PRINTF ( 3 , 4 )` |
| [`net\curl_msprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L60) | `CURL_EXTERN int curl_msprintf ( char * buffer , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )` |
| [`net\curl_mvaprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L76) | `CURL_EXTERN char * curl_mvaprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )` |
| [`net\curl_mvfprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L67) | `CURL_EXTERN int curl_mvfprintf ( FILE * fd , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )` |
| [`net\curl_mvprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L65) | `CURL_EXTERN int curl_mvprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )` |
| [`net\curl_mvsnprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L71) | `CURL_EXTERN int curl_mvsnprintf ( char * buffer , size_t maxlength , const char * format , va_list args ) CURL_TEMP_PRINTF ( 3 , 0 )` |
| [`net\curl_mvsprintf`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L69) | `CURL_EXTERN int curl_mvsprintf ( char * buffer , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )` |

#### `curl/multi.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_multi_add_handle`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L135) | `CURL_EXTERN CURLMcode curl_multi_add_handle ( CURLM * m , CURL * curl )` |
| [`net\curl_multi_assign`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L450) | `CURL_EXTERN CURLMcode curl_multi_assign ( CURLM * m , curl_socket_t sockfd , void * sockp )` |
| [`net\curl_multi_cleanup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L229) | `CURL_EXTERN CURLMcode curl_multi_cleanup ( CURLM * m )` |
| [`net\curl_multi_fdset`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L157) | `CURL_EXTERN CURLMcode curl_multi_fdset ( CURLM * m , fd_set * read_fd_set , fd_set * write_fd_set , fd_set * exc_fd_set , int * max_fd )` |
| [`net\curl_multi_get_handles`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L463) | `CURL_EXTERN CURL * * curl_multi_get_handles ( CURLM * m )` |
| [`net\curl_multi_get_offt`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L492) | `CURL_EXTERN CURLMcode curl_multi_get_offt ( CURLM * m , CURLMinfo_offt info , curl_off_t * pvalue )` |
| [`net\curl_multi_info_read`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L259) | `CURL_EXTERN CURLMsg * curl_multi_info_read ( CURLM * m , int * msgs_in_queue )` |
| [`net\curl_multi_init`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L126) | `CURL_EXTERN CURLM * curl_multi_init ( void )` |
| [`net\curl_multi_notify_disable`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L551) | `CURL_EXTERN CURLMcode curl_multi_notify_disable ( CURLM * m , unsigned int notification )` |
| [`net\curl_multi_notify_enable`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L554) | `CURL_EXTERN CURLMcode curl_multi_notify_enable ( CURLM * m , unsigned int notification )` |
| [`net\curl_multi_perform`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L216) | `CURL_EXTERN CURLMcode curl_multi_perform ( CURLM * m , int * running_handles )` |
| [`net\curl_multi_poll`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L185) | `CURL_EXTERN CURLMcode curl_multi_poll ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )` |
| [`net\curl_multi_remove_handle`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L145) | `CURL_EXTERN CURLMcode curl_multi_remove_handle ( CURLM * m , CURL * curl )` |
| [`net\curl_multi_setopt`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L438) | `CURL_EXTERN CURLMcode curl_multi_setopt ( CURLM * m , CURLMoption option , ... )` |
| [`net\curl_multi_socket`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L317) | `CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket ( CURLM * m , curl_socket_t s , int * running_handles )` |
| [`net\curl_multi_socket_action`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L319) | `CURL_EXTERN CURLMcode curl_multi_socket_action ( CURLM * m , curl_socket_t s , int ev_bitmask , int * running_handles )` |
| [`net\curl_multi_socket_all`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L325) | `CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket_all ( CURLM * m , int * running_handles )` |
| [`net\curl_multi_strerror`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L271) | `CURL_EXTERN const char * curl_multi_strerror ( CURLMcode error )` |
| [`net\curl_multi_timeout`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L343) | `CURL_EXTERN CURLMcode curl_multi_timeout ( CURLM * m , long * timeout_ms )` |
| [`net\curl_multi_wait`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L171) | `CURL_EXTERN CURLMcode curl_multi_wait ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )` |
| [`net\curl_multi_waitfds`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L531) | `CURL_EXTERN CURLMcode curl_multi_waitfds ( CURLM * m , struct curl_waitfd * ufds , unsigned int size , unsigned int * fd_count )` |
| [`net\curl_multi_wakeup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L198) | `CURL_EXTERN CURLMcode curl_multi_wakeup ( CURLM * m )` |
| [`net\curl_pushheader_byname`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L513) | `CURL_EXTERN char * curl_pushheader_byname ( struct curl_pushheaders * h , const char * name )` |
| [`net\curl_pushheader_bynum`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L511) | `CURL_EXTERN char * curl_pushheader_bynum ( struct curl_pushheaders * h , size_t num )` |

#### `curl/options.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_easy_option_by_id`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L62) | `CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_id ( CURLoption id )` |
| [`net\curl_easy_option_by_name`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L59) | `CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_name ( const char * name )` |
| [`net\curl_easy_option_next`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L65) | `CURL_EXTERN const struct curl_easyoption * curl_easy_option_next ( const struct curl_easyoption * prev )` |

#### `curl/stdcheaders.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\fread`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L29) | `size_t fread ( void * , size_t , size_t , FILE * )` |
| [`net\fwrite`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L30) | `size_t fwrite ( const void * , size_t , size_t , FILE * )` |
| [`net\strcasecmp`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L32) | `int strcasecmp ( const char * , const char * )` |
| [`net\strncasecmp`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L33) | `int strncasecmp ( const char * , const char * , size_t )` |

#### `curl/typecheck-gcc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\Wcurl_easy_getinfo_err_curl_certinfo`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L384) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to " "'struct curl_certinfo *'" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_curl_certinfo ( void )` |
| [`net\Wcurl_easy_getinfo_err_curl_off_t`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L389) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to curl_off_t" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_curl_off_t ( void )` |
| [`net\Wcurl_easy_getinfo_err_curl_slist`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L379) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to 'struct curl_slist *'" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_curl_slist ( void )` |
| [`net\Wcurl_easy_getinfo_err_curl_socket`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L387) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to curl_socket_t" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_curl_socket ( void )` |
| [`net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L381) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to " "'struct curl_tlssessioninfo *'" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_curl_tlssessioninfo ( void )` |
| [`net\Wcurl_easy_getinfo_err_double`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L377) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to double" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_double ( void )` |
| [`net\Wcurl_easy_getinfo_err_long`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L375) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to long" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_long ( void )` |
| [`net\Wcurl_easy_getinfo_err_string`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L373) | `static void __attribute__ ( ( __warning__ ( "curl_easy_getinfo expects a pointer to 'char *'" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_getinfo_err_string ( void )` |
| [`net\Wcurl_easy_setopt_err_CURLSH`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L371) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a CURLSH* argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_CURLSH ( void )` |
| [`net\Wcurl_easy_setopt_err_FILE`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L359) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'FILE *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_FILE ( void )` |
| [`net\Wcurl_easy_setopt_err_cb_data`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L327) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a " "private data pointer as argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_cb_data ( void )` |
| [`net\Wcurl_easy_setopt_err_chunk_bgn_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L330) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_chunk_bgn_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_chunk_bgn_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_chunk_end_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L332) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_chunk_end_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_chunk_end_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_close_socket_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L334) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_closesocket_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_close_socket_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_conv_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L323) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_conv_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_conv_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_curl`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L357) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'CURL *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curl ( void )` |
| [`net\Wcurl_easy_setopt_err_curl_httpost`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L363) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'struct curl_httppost *' " "argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curl_httpost ( void )` |
| [`net\Wcurl_easy_setopt_err_curl_mimepost`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L366) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'curl_mime *' " "argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curl_mimepost ( void )` |
| [`net\Wcurl_easy_setopt_err_curl_off_t`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L296) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_off_t argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curl_off_t ( void )` |
| [`net\Wcurl_easy_setopt_err_curl_slist`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L369) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'struct curl_slist *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curl_slist ( void )` |
| [`net\Wcurl_easy_setopt_err_curlu`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L355) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'CURLU *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_curlu ( void )` |
| [`net\Wcurl_easy_setopt_err_debug_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L319) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_debug_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_debug_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_error_buffer`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L352) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a " "char buffer of CURL_ERROR_SIZE as argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_error_buffer ( void )` |
| [`net\Wcurl_easy_setopt_err_fnmatch_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L336) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_fnmatch_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_fnmatch_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_hstsread_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L338) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_hstsread_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_hstsread_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_hstswrite_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L340) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_hstswrite_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_hstswrite_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_interleave_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L346) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_interleave_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_interleave_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_ioctl_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L308) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_ioctl_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_ioctl_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_long`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L294) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a long argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_long ( void )` |
| [`net\Wcurl_easy_setopt_err_opensocket_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L312) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a " "curl_opensocket_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_opensocket_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_postfields`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L361) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a 'void *' or 'char *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_postfields ( void )` |
| [`net\Wcurl_easy_setopt_err_prereq_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L348) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_prereq_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_prereq_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_progress_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L315) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_progress_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_progress_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_read_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L306) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_read_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_read_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_resolver_start_callback`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L303) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a " "curl_resolver_start_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_resolver_start_callback ( void )` |
| [`net\Wcurl_easy_setopt_err_seek_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L325) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_seek_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_seek_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_sockopt_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L310) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_sockopt_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_sockopt_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_ssh_hostkey_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L344) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_sshhostkeycallback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_ssh_hostkey_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_ssh_key_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L342) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_sshkeycallback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_ssh_key_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_ssl_ctx_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L321) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_ssl_ctx_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_ssl_ctx_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_string`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L298) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a " "string ('char *' or []char) argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_string ( void )` |
| [`net\Wcurl_easy_setopt_err_trailer_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L350) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_trailerfunc_ok argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_trailer_cb ( void )` |
| [`net\Wcurl_easy_setopt_err_write_callback`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L301) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_write_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_write_callback ( void )` |
| [`net\Wcurl_easy_setopt_err_xferinfo_cb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L317) | `static void __attribute__ ( ( __warning__ ( "curl_easy_setopt expects a curl_xferinfo_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_easy_setopt_err_xferinfo_cb ( void )` |
| [`net\Wcurl_multi_setopt_err_cb_data`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L281) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a 'void *' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_cb_data ( void )` |
| [`net\Wcurl_multi_setopt_err_charpp`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L283) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a 'char **' argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_charpp ( void )` |
| [`net\Wcurl_multi_setopt_err_curl_off_t`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L279) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a curl_off_t argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_curl_off_t ( void )` |
| [`net\Wcurl_multi_setopt_err_long`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L277) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a long argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_long ( void )` |
| [`net\Wcurl_multi_setopt_err_notifycb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L287) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a curl_notify_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_notifycb ( void )` |
| [`net\Wcurl_multi_setopt_err_pushcb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L285) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a curl_push_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_pushcb ( void )` |
| [`net\Wcurl_multi_setopt_err_socketcb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L289) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a curl_socket_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_socketcb ( void )` |
| [`net\Wcurl_multi_setopt_err_timercb`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L291) | `static void __attribute__ ( ( __warning__ ( "curl_multi_setopt expects a curl_multi_timer_callback argument" ) ) ) __attribute__ ( ( __unused__ ) ) __attribute__ ( ( __noinline__ ) ) Wcurl_multi_setopt_err_timercb ( void )` |

#### `curl/urlapi.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_url`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L114) | curl\_url() creates a new CURLU handle and returns a pointer to it. `CURL_EXTERN CURLU * curl_url ( void )` |
| [`net\curl_url_cleanup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L121) | curl\_url\_cleanup() frees the CURLU handle and related resources used for the URL parsing. `CURL_EXTERN void curl_url_cleanup ( CURLU * u )` |
| [`net\curl_url_dup`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L127) | curl\_url\_dup() duplicates a CURLU handle and returns a new copy. `CURL_EXTERN CURLU * curl_url_dup ( const CURLU * in )` |
| [`net\curl_url_get`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L134) | curl\_url\_get() extracts a specific part of the URL from a CURLU handle. `CURL_EXTERN CURLUcode curl_url_get ( const CURLU * u , CURLUPart what , char * * part , unsigned int flags )` |
| [`net\curl_url_set`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L142) | curl\_url\_set() sets a specific part of the URL in a CURLU handle. `CURL_EXTERN CURLUcode curl_url_set ( CURLU * u , CURLUPart what , const char * part , unsigned int flags )` |
| [`net\curl_url_strerror`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L150) | curl\_url\_strerror() turns a CURLUcode value into the equivalent human readable error string. `CURL_EXTERN const char * curl_url_strerror ( CURLUcode error )` |

#### `curl/websockets.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\curl_ws_meta`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L92) | `CURL_EXTERN const struct curl_ws_frame * curl_ws_meta ( CURL * curl )` |
| [`net\curl_ws_recv`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L55) | `CURL_EXTERN CURLcode curl_ws_recv ( CURL * curl , void * buffer , size_t buflen , size_t * recv , const struct curl_ws_frame * * metap )` |
| [`net\curl_ws_send`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L70) | `CURL_EXTERN CURLcode curl_ws_send ( CURL * curl , const void * buffer_arg , size_t buflen , size_t * sent , curl_off_t fragsize , unsigned int flags )` |
| [`net\curl_ws_start_frame`](../../third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L84) | `CURL_EXTERN CURLcode curl_ws_start_frame ( CURL * curl , unsigned int flags , curl_off_t frame_len )` |

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
