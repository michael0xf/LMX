# HTTP

[Все группы операторов](../operators.ru.md)

Группа: `net\http`.

<a id="library-http-parser-llhttp"></a>
## llhttp

Пошаговый разбор HTTP-сообщений с явными настройками parser и необязательными синхронными callbacks.

[Справка библиотеки](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/http_parser_llhttp.lm3) · [Каталог операций](../../docs/core_catalog/catalog/http_parser_llhttp.lmx)

### Пример

Чтение старшей версии HTTP, равной 1, после разбора полного запроса GET HTTP/1.1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_http_parser_llhttp\capi_1a66d89f3f5099e5(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Live LLHTTP request parser after successful llhttp\_execute of ASCII "GET / HTTP/1.1\\r\\nHost: example\\r\\n\\r\\n" using initialized settings. |

Условия примера:

- The fixture checks HPE\_OK before inspecting version fields and keeps parser settings/callbacks live through parsing.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`net\http\llhttp__internal_execute`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L43) | `int llhttp__internal_execute ( llhttp__internal_t * s , const char * p , const char * endp )` |
| [`net\http\llhttp__internal_init`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L42) | `int llhttp__internal_init ( llhttp__internal_t * s )` |
| [`net\http\llhttp_alloc`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L629) | `LLHTTP_EXPORT llhttp_t * llhttp_alloc ( llhttp_type_t type )` |
| [`net\http\llhttp_errno_name`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L759) | `LLHTTP_EXPORT const char * llhttp_errno_name ( llhttp_errno_t err )` |
| [`net\http\llhttp_execute`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L679) | `LLHTTP_EXPORT llhttp_errno_t llhttp_execute ( llhttp_t * parser , const char * data , size_t len )` |
| [`net\http\llhttp_finish`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L690) | `LLHTTP_EXPORT llhttp_errno_t llhttp_finish ( llhttp_t * parser )` |
| [`net\http\llhttp_free`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L632) | `LLHTTP_EXPORT void llhttp_free ( llhttp_t * parser )` |
| [`net\http\llhttp_get_errno`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L731) | `LLHTTP_EXPORT llhttp_errno_t llhttp_get_errno ( const llhttp_t * parser )` |
| [`net\http\llhttp_get_error_pos`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L755) | `LLHTTP_EXPORT const char * llhttp_get_error_pos ( const llhttp_t * parser )` |
| [`net\http\llhttp_get_error_reason`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L739) | `LLHTTP_EXPORT const char * llhttp_get_error_reason ( const llhttp_t * parser )` |
| [`net\http\llhttp_get_http_major`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L638) | `LLHTTP_EXPORT uint8_t llhttp_get_http_major ( llhttp_t * parser )` |
| [`net\http\llhttp_get_http_minor`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L641) | `LLHTTP_EXPORT uint8_t llhttp_get_http_minor ( llhttp_t * parser )` |
| [`net\http\llhttp_get_method`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L644) | `LLHTTP_EXPORT uint8_t llhttp_get_method ( llhttp_t * parser )` |
| [`net\http\llhttp_get_status_code`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L647) | `LLHTTP_EXPORT int llhttp_get_status_code ( llhttp_t * parser )` |
| [`net\http\llhttp_get_type`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L635) | `LLHTTP_EXPORT uint8_t llhttp_get_type ( llhttp_t * parser )` |
| [`net\http\llhttp_get_upgrade`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L650) | `LLHTTP_EXPORT uint8_t llhttp_get_upgrade ( llhttp_t * parser )` |
| [`net\http\llhttp_init`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L625) | `LLHTTP_EXPORT void llhttp_init ( llhttp_t * parser , llhttp_type_t type , const llhttp_settings_t * settings )` |
| [`net\http\llhttp_message_needs_eof`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L696) | `LLHTTP_EXPORT int llhttp_message_needs_eof ( const llhttp_t * parser )` |
| [`net\http\llhttp_method_name`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L763) | `LLHTTP_EXPORT const char * llhttp_method_name ( llhttp_method_t method )` |
| [`net\http\llhttp_pause`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L711) | `LLHTTP_EXPORT void llhttp_pause ( llhttp_t * parser )` |
| [`net\http\llhttp_reset`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L656) | `LLHTTP_EXPORT void llhttp_reset ( llhttp_t * parser )` |
| [`net\http\llhttp_resume`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L719) | `LLHTTP_EXPORT void llhttp_resume ( llhttp_t * parser )` |
| [`net\http\llhttp_resume_after_upgrade`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L727) | `LLHTTP_EXPORT void llhttp_resume_after_upgrade ( llhttp_t * parser )` |
| [`net\http\llhttp_set_error_reason`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L747) | `LLHTTP_EXPORT void llhttp_set_error_reason ( llhttp_t * parser , const char * reason )` |
| [`net\http\llhttp_set_lenient_chunked_length`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L795) | `LLHTTP_EXPORT void llhttp_set_lenient_chunked_length ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_data_after_close`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L851) | `LLHTTP_EXPORT void llhttp_set_lenient_data_after_close ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_header_value_relaxed`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L917) | `LLHTTP_EXPORT void llhttp_set_lenient_header_value_relaxed ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_headers`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L780) | `LLHTTP_EXPORT void llhttp_set_lenient_headers ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_keep_alive`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L811) | `LLHTTP_EXPORT void llhttp_set_lenient_keep_alive ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L876) | `LLHTTP_EXPORT void llhttp_set_lenient_optional_cr_before_lf ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L888) | `LLHTTP_EXPORT void llhttp_set_lenient_optional_crlf_after_chunk ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L863) | `LLHTTP_EXPORT void llhttp_set_lenient_optional_lf_after_cr ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L900) | `LLHTTP_EXPORT void llhttp_set_lenient_spaces_after_chunk_size ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_transfer_encoding`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L826) | `LLHTTP_EXPORT void llhttp_set_lenient_transfer_encoding ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_set_lenient_version`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L838) | `LLHTTP_EXPORT void llhttp_set_lenient_version ( llhttp_t * parser , int enabled )` |
| [`net\http\llhttp_settings_init`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L660) | `LLHTTP_EXPORT void llhttp_settings_init ( llhttp_settings_t * settings )` |
| [`net\http\llhttp_should_keep_alive`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L702) | `LLHTTP_EXPORT int llhttp_should_keep_alive ( const llhttp_t * parser )` |
| [`net\http\llhttp_status_name`](../../third_party/lmx_c99_compact/vendor/llhttp/include/llhttp.h#L767) | `LLHTTP_EXPORT const char * llhttp_status_name ( llhttp_status_t status )` |

[Все группы операторов](../operators.ru.md)
