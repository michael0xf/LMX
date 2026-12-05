# APR-util

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Дополнительные утилиты APR, включая Base64 с явным расчётом выходного буфера.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Пример

Вычисление выходной ёмкости для кодирования трёх байтов в Base64.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr_util\capi_4995926417c4fdcd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_len` | `3` — Input byte length, excluding any source NUL terminator. |

Условия примера:

- The result includes the destination NUL: three bytes produce four Base64 characters plus one terminator.

В проверке примера ожидается: `5`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\apr_base64_decode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97) | Decode a string to plain text `APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )` |
| [`document\binary\apr_base64_decode_binary`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105) | Decode an EBCDIC string to plain text `APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )` |
| [`document\binary\apr_base64_decode_len`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89) | Determine the maximum buffer length required to decode the plain text string given the encoded string. `APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )` |
| [`document\binary\apr_base64_encode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69) | Encode a text string using base64encoding. `APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )` |
| [`document\binary\apr_base64_encode_binary`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79) | Encode an EBCDIC string using base64encoding. `APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )` |
| [`document\binary\apr_base64_encode_len`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60) | Given the length of an un-encoded string, get the length of the encoded string. `APU_DECLARE ( int ) apr_base64_encode_len ( int len )` |

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
