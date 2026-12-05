# tinycbor

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

<a id="library-storage-extra-tinycbor"></a>
## tinycbor

A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results.

[Library help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) · [Operation catalog](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx)

### Example

Encode unsigned integer 24 and measure the resulting two-byte CBOR representation.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_tinycbor\capi_b4614a8ac8da2f6c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_encoder` | A CborEncoder initialized with an eight-byte destination and flags=0, after a successful cbor\_encode\_uint of 24. |
| `arg_buffer` | The same original buffer pointer passed to cbor\_encoder\_init. |

Conditions of this example:

- Check cbor\_encode\_uint returned CborNoError before querying the buffer size; the destination must not have overflowed.
- The buffer remains caller-owned. The encoder and original buffer pointer must refer to the same live allocation.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\binary\cbor_encode_boolean`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L255) | `CBOR_INLINE_API CborError cbor_encode_boolean ( CborEncoder * encoder , bool value )` |
| [`document\binary\cbor_encode_byte_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L251) | `CBOR_API CborError cbor_encode_byte_string ( CborEncoder * encoder , const uint8_t * string , size_t length )` |
| [`document\binary\cbor_encode_double`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L267) | `CBOR_INLINE_API CborError cbor_encode_double ( CborEncoder * encoder , double value )` |
| [`document\binary\cbor_encode_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L265) | `CBOR_INLINE_API CborError cbor_encode_float ( CborEncoder * encoder , float value )` |
| [`document\binary\cbor_encode_float_as_half_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L264) | `CBOR_API CborError cbor_encode_float_as_half_float ( CborEncoder * encoder , float value )` |
| [`document\binary\cbor_encode_floating_point`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L252) | `CBOR_API CborError cbor_encode_floating_point ( CborEncoder * encoder , CborType fpType , const void * value )` |
| [`document\binary\cbor_encode_half_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L262) | `CBOR_INLINE_API CborError cbor_encode_half_float ( CborEncoder * encoder , const void * value )` |
| [`document\binary\cbor_encode_int`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L244) | `CBOR_API CborError cbor_encode_int ( CborEncoder * encoder , int64_t value )` |
| [`document\binary\cbor_encode_negative_int`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L245) | `CBOR_API CborError cbor_encode_negative_int ( CborEncoder * encoder , uint64_t absolute_value )` |
| [`document\binary\cbor_encode_null`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L257) | `CBOR_INLINE_API CborError cbor_encode_null ( CborEncoder * encoder )` |
| [`document\binary\cbor_encode_raw`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L253) | `CBOR_API CborError cbor_encode_raw ( CborEncoder * encoder , const uint8_t * raw , size_t length )` |
| [`document\binary\cbor_encode_simple_value`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L246) | `CBOR_API CborError cbor_encode_simple_value ( CborEncoder * encoder , uint8_t value )` |
| [`document\binary\cbor_encode_tag`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L247) | `CBOR_API CborError cbor_encode_tag ( CborEncoder * encoder , CborTag tag )` |
| [`document\binary\cbor_encode_text_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L248) | `CBOR_API CborError cbor_encode_text_string ( CborEncoder * encoder , const char * string , size_t length )` |
| [`document\binary\cbor_encode_text_stringz`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L249) | `CBOR_INLINE_API CborError cbor_encode_text_stringz ( CborEncoder * encoder , const char * string )` |
| [`document\binary\cbor_encode_uint`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L243) | `CBOR_API CborError cbor_encode_uint ( CborEncoder * encoder , uint64_t value )` |
| [`document\binary\cbor_encode_undefined`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L259) | `CBOR_INLINE_API CborError cbor_encode_undefined ( CborEncoder * encoder )` |
| [`document\binary\cbor_encoder_close_container`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L272) | `CBOR_API CborError cbor_encoder_close_container ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )` |
| [`document\binary\cbor_encoder_close_container_checked`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L273) | `CBOR_API CborError cbor_encoder_close_container_checked ( CborEncoder * parentEncoder , const CborEncoder * containerEncoder )` |
| [`document\binary\cbor_encoder_create_array`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L270) | `CBOR_API CborError cbor_encoder_create_array ( CborEncoder * parentEncoder , CborEncoder * arrayEncoder , size_t length )` |
| [`document\binary\cbor_encoder_create_map`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L271) | `CBOR_API CborError cbor_encoder_create_map ( CborEncoder * parentEncoder , CborEncoder * mapEncoder , size_t length )` |
| [`document\binary\cbor_encoder_get_buffer_size`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L280) | `CBOR_INLINE_API size_t cbor_encoder_get_buffer_size ( const CborEncoder * encoder , const uint8_t * buffer )` |
| [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L285) | `CBOR_INLINE_API size_t cbor_encoder_get_extra_bytes_needed ( const CborEncoder * encoder )` |
| [`document\binary\cbor_encoder_init`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L241) | `CBOR_API void cbor_encoder_init ( CborEncoder * encoder , uint8_t * buffer , size_t size , int flags )` |
| [`document\binary\cbor_encoder_init_writer`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L242) | `CBOR_API void cbor_encoder_init_writer ( CborEncoder * encoder , CborEncoderWriteFunction writer , void * )` |
| [`document\binary\cbor_error_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L206) | `CBOR_API const char * cbor_error_string ( CborError error )` |
| [`document\binary\cbor_parser_init`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L355) | `CBOR_API CborError cbor_parser_init ( const uint8_t * buffer , size_t size , uint32_t flags , CborParser * parser , CborValue * it )` |
| [`document\binary\cbor_parser_init_reader`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L356) | `CBOR_API CborError cbor_parser_init_reader ( const struct CborParserOperations * ops , CborParser * parser , CborValue * it , void * token )` |
| [`document\binary\cbor_value_advance`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L366) | `CBOR_API CborError cbor_value_advance ( CborValue * it )` |
| [`document\binary\cbor_value_advance_fixed`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L365) | `CBOR_API CborError cbor_value_advance_fixed ( CborValue * it )` |
| [`document\binary\cbor_value_at_end`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L360) | `CBOR_INLINE_API bool cbor_value_at_end ( const CborValue * it )` |
| [`document\binary\cbor_value_begin_string_iteration`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L533) | `CBOR_INLINE_API CborError cbor_value_begin_string_iteration ( CborValue * value )` |
| [`document\binary\cbor_value_calculate_string_length`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L491) | `CBOR_API CborError cbor_value_calculate_string_length ( const CborValue * value , size_t * length )` |
| [`document\binary\cbor_value_copy_byte_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L499) | `CBOR_INLINE_API CborError cbor_value_copy_byte_string ( const CborValue * value , uint8_t * buffer , size_t * buflen , CborValue * next )` |
| [`document\binary\cbor_value_copy_text_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L493) | `CBOR_INLINE_API CborError cbor_value_copy_text_string ( const CborValue * value , char * buffer , size_t * buflen , CborValue * next )` |
| [`document\binary\cbor_value_dup_byte_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L512) | `CBOR_INLINE_API CborError cbor_value_dup_byte_string ( const CborValue * value , uint8_t * * buffer , size_t * buflen , CborValue * next )` |
| [`document\binary\cbor_value_dup_text_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L506) | `CBOR_INLINE_API CborError cbor_value_dup_text_string ( const CborValue * value , char * * buffer , size_t * buflen , CborValue * next )` |
| [`document\binary\cbor_value_enter_container`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L369) | `CBOR_API CborError cbor_value_enter_container ( const CborValue * it , CborValue * recursed )` |
| [`document\binary\cbor_value_finish_string_iteration`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L541) | `CBOR_INLINE_API CborError cbor_value_finish_string_iteration ( CborValue * value )` |
| [`document\binary\cbor_value_get_array_length`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L570) | `CBOR_INLINE_API CborError cbor_value_get_array_length ( const CborValue * value , size_t * length )` |
| [`document\binary\cbor_value_get_boolean`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L393) | `CBOR_INLINE_API CborError cbor_value_get_boolean ( const CborValue * value , bool * result )` |
| [`document\binary\cbor_value_get_byte_string_chunk`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L555) | `CBOR_INLINE_API CborError cbor_value_get_byte_string_chunk ( const CborValue * value , const uint8_t * * bufferptr , size_t * len , CborValue * next )` |
| [`document\binary\cbor_value_get_double`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L626) | `CBOR_INLINE_API CborError cbor_value_get_double ( const CborValue * value , double * result )` |
| [`document\binary\cbor_value_get_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L614) | `CBOR_INLINE_API CborError cbor_value_get_float ( const CborValue * value , float * result )` |
| [`document\binary\cbor_value_get_half_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L602) | `CBOR_INLINE_API CborError cbor_value_get_half_float ( const CborValue * value , void * result )` |
| [`document\binary\cbor_value_get_half_float_as_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L601) | `CBOR_API CborError cbor_value_get_half_float_as_float ( const CborValue * value , float * result )` |
| [`document\binary\cbor_value_get_int`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L441) | `CBOR_INLINE_API CborError cbor_value_get_int ( const CborValue * value , int * result )` |
| [`document\binary\cbor_value_get_int64`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L432) | `CBOR_INLINE_API CborError cbor_value_get_int64 ( const CborValue * value , int64_t * result )` |
| [`document\binary\cbor_value_get_int64_checked`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L450) | `CBOR_API CborError cbor_value_get_int64_checked ( const CborValue * value , int64_t * result )` |
| [`document\binary\cbor_value_get_int_checked`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L451) | `CBOR_API CborError cbor_value_get_int_checked ( const CborValue * value , int * result )` |
| [`document\binary\cbor_value_get_map_length`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L583) | `CBOR_INLINE_API CborError cbor_value_get_map_length ( const CborValue * value , size_t * length )` |
| [`document\binary\cbor_value_get_next_byte`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L362) | `CBOR_INLINE_API const uint8_t * cbor_value_get_next_byte ( const CborValue * it )` |
| [`document\binary\cbor_value_get_raw_integer`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L418) | `CBOR_INLINE_API CborError cbor_value_get_raw_integer ( const CborValue * value , uint64_t * result )` |
| [`document\binary\cbor_value_get_simple_type`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L403) | `CBOR_INLINE_API CborError cbor_value_get_simple_type ( const CborValue * value , uint8_t * result )` |
| [`document\binary\cbor_value_get_string_chunk_size`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L520) | `CBOR_INLINE_API CborError cbor_value_get_string_chunk_size ( const CborValue * value , size_t * len )` |
| [`document\binary\cbor_value_get_string_length`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L473) | `CBOR_INLINE_API CborError cbor_value_get_string_length ( const CborValue * value , size_t * length )` |
| [`document\binary\cbor_value_get_tag`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L459) | `CBOR_INLINE_API CborError cbor_value_get_tag ( const CborValue * value , CborTag * result )` |
| [`document\binary\cbor_value_get_text_string_chunk`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L549) | `CBOR_INLINE_API CborError cbor_value_get_text_string_chunk ( const CborValue * value , const char * * bufferptr , size_t * len , CborValue * next )` |
| [`document\binary\cbor_value_get_type`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L381) | `CBOR_INLINE_API CborType cbor_value_get_type ( const CborValue * value )` |
| [`document\binary\cbor_value_get_uint64`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L425) | `CBOR_INLINE_API CborError cbor_value_get_uint64 ( const CborValue * value , uint64_t * result )` |
| [`document\binary\cbor_value_is_array`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L565) | `CBOR_INLINE_API bool cbor_value_is_array ( const CborValue * value )` |
| [`document\binary\cbor_value_is_boolean`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L391) | `CBOR_INLINE_API bool cbor_value_is_boolean ( const CborValue * value )` |
| [`document\binary\cbor_value_is_byte_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L468) | `CBOR_INLINE_API bool cbor_value_is_byte_string ( const CborValue * value )` |
| [`document\binary\cbor_value_is_container`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L367) | `CBOR_INLINE_API bool cbor_value_is_container ( const CborValue * it )` |
| [`document\binary\cbor_value_is_double`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L624) | `CBOR_INLINE_API bool cbor_value_is_double ( const CborValue * value )` |
| [`document\binary\cbor_value_is_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L612) | `CBOR_INLINE_API bool cbor_value_is_float ( const CborValue * value )` |
| [`document\binary\cbor_value_is_half_float`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L599) | `CBOR_INLINE_API bool cbor_value_is_half_float ( const CborValue * value )` |
| [`document\binary\cbor_value_is_integer`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L411) | `CBOR_INLINE_API bool cbor_value_is_integer ( const CborValue * value )` |
| [`document\binary\cbor_value_is_length_known`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L453) | `CBOR_INLINE_API bool cbor_value_is_length_known ( const CborValue * value )` |
| [`document\binary\cbor_value_is_map`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L567) | `CBOR_INLINE_API bool cbor_value_is_map ( const CborValue * value )` |
| [`document\binary\cbor_value_is_negative_integer`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L415) | `CBOR_INLINE_API bool cbor_value_is_negative_integer ( const CborValue * value )` |
| [`document\binary\cbor_value_is_null`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L385) | `CBOR_INLINE_API bool cbor_value_is_null ( const CborValue * value )` |
| [`document\binary\cbor_value_is_simple_type`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L401) | `CBOR_INLINE_API bool cbor_value_is_simple_type ( const CborValue * value )` |
| [`document\binary\cbor_value_is_tag`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L457) | `CBOR_INLINE_API bool cbor_value_is_tag ( const CborValue * value )` |
| [`document\binary\cbor_value_is_text_string`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L470) | `CBOR_INLINE_API bool cbor_value_is_text_string ( const CborValue * value )` |
| [`document\binary\cbor_value_is_undefined`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L387) | `CBOR_INLINE_API bool cbor_value_is_undefined ( const CborValue * value )` |
| [`document\binary\cbor_value_is_unsigned_integer`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L413) | `CBOR_INLINE_API bool cbor_value_is_unsigned_integer ( const CborValue * value )` |
| [`document\binary\cbor_value_is_valid`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L379) | `CBOR_INLINE_API bool cbor_value_is_valid ( const CborValue * value )` |
| [`document\binary\cbor_value_leave_container`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L370) | `CBOR_API CborError cbor_value_leave_container ( CborValue * it , const CborValue * recursed )` |
| [`document\binary\cbor_value_map_find_value`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L596) | `CBOR_API CborError cbor_value_map_find_value ( const CborValue * map , const char * string , CborValue * element )` |
| [`document\binary\cbor_value_reparse`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L364) | `CBOR_API CborError cbor_value_reparse ( CborValue * it )` |
| [`document\binary\cbor_value_skip_tag`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L465) | `CBOR_API CborError cbor_value_skip_tag ( CborValue * it )` |
| [`document\binary\cbor_value_string_iteration_at_end`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L526) | `CBOR_INLINE_API bool cbor_value_string_iteration_at_end ( const CborValue * value )` |
| [`document\binary\cbor_value_text_string_equals`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L562) | `CBOR_API CborError cbor_value_text_string_equals ( const CborValue * value , const char * string , bool * result )` |
| [`document\binary\cbor_value_to_pretty`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L712) | `CBOR_INLINE_API CborError cbor_value_to_pretty ( FILE * out , const CborValue * value )` |
| [`document\binary\cbor_value_to_pretty_advance`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L711) | `CBOR_API CborError cbor_value_to_pretty_advance ( FILE * out , CborValue * value )` |
| [`document\binary\cbor_value_to_pretty_advance_flags`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L710) | `CBOR_API CborError cbor_value_to_pretty_advance_flags ( FILE * out , CborValue * value , int flags )` |
| [`document\binary\cbor_value_to_pretty_stream`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L706) | `CBOR_API CborError cbor_value_to_pretty_stream ( CborStreamFunction streamFunction , void * token , CborValue * value , int flags )` |
| [`document\binary\cbor_value_validate`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L680) | `CBOR_API CborError cbor_value_validate ( const CborValue * it , uint32_t flags )` |
| [`document\binary\cbor_value_validate_basic`](../../third_party/lmx_c99_compact/vendor/tinycbor/src/cbor.h#L358) | `CBOR_API CborError cbor_value_validate_basic ( const CborValue * it )` |

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
