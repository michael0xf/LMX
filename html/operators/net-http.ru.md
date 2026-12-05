# Запросы HTTP

Запросы HTTP — библиотека llhttp.

[Все группы операторов](../operators.ru.md)

Группа: `net\http`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| llhttp | [Справка](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/http_parser_llhttp.lm3) | [Каталог](../../docs/core_catalog/catalog/http_parser_llhttp.lmx) |

## Содержание

- [Разбор запросов и ответов](#purpose-parsing)
- [Заголовки и тело сообщения](#purpose-messages)
- [Состояние и callback](#purpose-configuration)

<a id="purpose-parsing"></a>
## Разбор запросов и ответов

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L47)
- [`net\http\llhttp_execute`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L53)
- [`net\http\llhttp_get_method`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L61)
- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L62)
- [`net\http\llhttp_method_name`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L67)
- [`net\http\llhttp_status_name`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L86)

<a id="purpose-messages"></a>
## Заголовки и тело сообщения

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L73)
- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L75)
- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L76)
- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L79)
- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L81)

<a id="purpose-configuration"></a>
## Состояние и callback

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L48)
- [`net\http\llhttp_alloc`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L49)
- [`net\http\llhttp_errno_name`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L52)
- [`net\http\llhttp_finish`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L54)
- [`net\http\llhttp_free`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L55)
- [`net\http\llhttp_get_errno`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L56)
- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L57)
- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L58)
- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L59)
- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L60)
- [`net\http\llhttp_get_type`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L63)
- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L64)
- [`net\http\llhttp_init`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L65)
- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L66)
- [`net\http\llhttp_pause`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L68)
- [`net\http\llhttp_reset`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L69)
- [`net\http\llhttp_resume`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L70)
- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L71)
- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L72)
- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L74)
- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L77)
- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L78)
- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L80)
- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L82)
- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L83)
- [`net\http\llhttp_settings_init`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L84)
- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/catalog/http_parser_llhttp.lmx#L85)

<a id="example-capi_1a66d89f3f5099e5"></a>
### Пример: `net\http\llhttp_get_http_major`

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
| `parser` | Живой парсер запросов LLHTTP после успешного `llhttp_execute` для ASCII-текста `"GET / HTTP/1.1\r\nHost: example\r\n\r\n"` с инициализированными настройками. |

Условия примера:

- Перед чтением полей версии пример проверяет `HPE_OK`; настройки парсера и callback остаются живыми на всё время разбора.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx)

[Все группы операторов](../operators.ru.md)
