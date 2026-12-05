# nanopb

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

<a id="library-archives-nanopb"></a>
## nanopb

Компактный кодер и декодер Protocol Buffers с генерируемыми описаниями сообщений и ограниченными потоками. Поля сообщения и время жизни callbacks должны соответствовать схеме.

[Справка библиотеки](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/archives_nanopb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/archives_nanopb.lmx)

### Пример

Кодирование беззнакового числа 150 в двухбайтовый varint Protocol Buffers.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_nanopb\capi_c147d1fb808842eb(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `stream` | A writable pb\_ostream\_t created with pb\_ostream\_from\_buffer over a live two-byte output buffer, reset before each test. |
| `value` | `150` — Unsigned integer to encode. |

Условия примера:

- Keep stream and buffer alive through the call and verify bytes\_written = 2 and output bytes \[150, 1\] after successful encoding.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/archives_nanopb.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `nanopb/pb.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\pb_default_field_callback`](../../third_party/lmx_c99_compact/vendor/nanopb/pb.h#L438) | `extern bool pb_default_field_callback ( pb_istream_t * istream , pb_ostream_t * ostream , const pb_field_t * field )` |

#### `nanopb/pb_common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\pb_field_iter_begin`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L16) | `bool pb_field_iter_begin ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , void * message )` |
| [`document\binary\pb_field_iter_begin_const`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L24) | `bool pb_field_iter_begin_const ( pb_field_iter_t * iter , const pb_msgdesc_t * desc , const void * message )` |
| [`document\binary\pb_field_iter_begin_extension`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L19) | `bool pb_field_iter_begin_extension ( pb_field_iter_t * iter , pb_extension_t * extension )` |
| [`document\binary\pb_field_iter_begin_extension_const`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L25) | `bool pb_field_iter_begin_extension_const ( pb_field_iter_t * iter , const pb_extension_t * extension )` |
| [`document\binary\pb_field_iter_find`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L33) | `bool pb_field_iter_find ( pb_field_iter_t * iter , uint32_t tag )` |
| [`document\binary\pb_field_iter_find_extension`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L37) | `bool pb_field_iter_find_extension ( pb_field_iter_t * iter )` |
| [`document\binary\pb_field_iter_next`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L29) | `bool pb_field_iter_next ( pb_field_iter_t * iter )` |
| [`document\binary\pb_validate_utf8`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_common.h#L41) | `bool pb_validate_utf8 ( const char * s )` |

#### `nanopb/pb_decode.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\pb_close_string_substream`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L210) | `bool pb_close_string_substream ( pb_istream_t * stream , pb_istream_t * substream )` |
| [`document\binary\pb_decode`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L97) | `bool pb_decode ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct )` |
| [`document\binary\pb_decode_bool`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L183) | `bool pb_decode_bool ( pb_istream_t * stream , bool * dest )` |
| [`document\binary\pb_decode_double_as_float`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L205) | `bool pb_decode_double_as_float ( pb_istream_t * stream , float * dest )` |
| [`document\binary\pb_decode_ex`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L125) | `bool pb_decode_ex ( pb_istream_t * stream , const pb_msgdesc_t * fields , void * dest_struct , unsigned int flags )` |
| [`document\binary\pb_decode_fixed32`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L195) | `bool pb_decode_fixed32 ( pb_istream_t * stream , void * dest )` |
| [`document\binary\pb_decode_fixed64`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L200) | `bool pb_decode_fixed64 ( pb_istream_t * stream , void * dest )` |
| [`document\binary\pb_decode_svarint`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L188) | `bool pb_decode_svarint ( pb_istream_t * stream , int64_t * dest )` |
| [`document\binary\pb_decode_tag`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L165) | `bool pb_decode_tag ( pb_istream_t * stream , pb_wire_type_t * wire_type , uint32_t * tag , bool * eof )` |
| [`document\binary\pb_decode_varint`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L173) | `bool pb_decode_varint ( pb_istream_t * stream , uint64_t * dest )` |
| [`document\binary\pb_decode_varint32`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L180) | `bool pb_decode_varint32 ( pb_istream_t * stream , uint32_t * dest )` |
| [`document\binary\pb_istream_from_buffer`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L151) | `pb_istream_t pb_istream_from_buffer ( const pb_byte_t * buf , size_t msglen )` |
| [`document\binary\pb_make_string_substream`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L209) | `bool pb_make_string_substream ( pb_istream_t * stream , pb_istream_t * substream )` |
| [`document\binary\pb_read`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L156) | `bool pb_read ( pb_istream_t * stream , pb_byte_t * buf , size_t count )` |
| [`document\binary\pb_release`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L137) | `void pb_release ( const pb_msgdesc_t * fields , void * dest_struct )` |
| [`document\binary\pb_skip_field`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_decode.h#L168) | `bool pb_skip_field ( pb_istream_t * stream , pb_wire_type_t wire_type )` |

#### `nanopb/pb_encode.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\pb_encode`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L77) | `bool pb_encode ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )` |
| [`document\binary\pb_encode_ex`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L93) | `bool pb_encode_ex ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct , unsigned int flags )` |
| [`document\binary\pb_encode_fixed32`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L170) | `bool pb_encode_fixed32 ( pb_ostream_t * stream , const void * value )` |
| [`document\binary\pb_encode_fixed64`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L175) | `bool pb_encode_fixed64 ( pb_ostream_t * stream , const void * value )` |
| [`document\binary\pb_encode_float_as_double`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L181) | `bool pb_encode_float_as_double ( pb_ostream_t * stream , float value )` |
| [`document\binary\pb_encode_string`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L166) | `bool pb_encode_string ( pb_ostream_t * stream , const pb_byte_t * buffer , size_t size )` |
| [`document\binary\pb_encode_submessage`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L189) | `bool pb_encode_submessage ( pb_ostream_t * stream , const pb_msgdesc_t * fields , const void * src_struct )` |
| [`document\binary\pb_encode_svarint`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L160) | `bool pb_encode_svarint ( pb_ostream_t * stream , int64_t value )` |
| [`document\binary\pb_encode_tag`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L147) | `bool pb_encode_tag ( pb_ostream_t * stream , pb_wire_type_t wiretype , uint32_t field_number )` |
| [`document\binary\pb_encode_tag_for_field`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L143) | `bool pb_encode_tag_for_field ( pb_ostream_t * stream , const pb_field_iter_t * field )` |
| [`document\binary\pb_encode_varint`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L152) | `bool pb_encode_varint ( pb_ostream_t * stream , uint64_t value )` |
| [`document\binary\pb_get_encoded_size`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L101) | `bool pb_get_encoded_size ( size_t * size , const pb_msgdesc_t * fields , const void * src_struct )` |
| [`document\binary\pb_ostream_from_buffer`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L114) | `pb_ostream_t pb_ostream_from_buffer ( pb_byte_t * buf , size_t bufsize )` |
| [`document\binary\pb_write`](../../third_party/lmx_c99_compact/vendor/nanopb/pb_encode.h#L134) | `bool pb_write ( pb_ostream_t * stream , const pb_byte_t * buf , size_t count )` |

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
