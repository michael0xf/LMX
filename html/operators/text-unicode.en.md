# Unicode

[All operator groups](../operators.en.md)

Group: `text\unicode`.

## Libraries

- [Embedded Artistry libc](#library-bundles-extra-ea-libc)
- [gb](#library-bundles-extra-gb)
- [libparserutils](#library-netsurf-extra-libparserutils)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)
- [libunibreak](#library-text-hash-extra-libunibreak)

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Portable libc-style helpers behind the lmx_ea_ namespace, avoiding collisions with host libc exports. Each allocation, stream and formatting helper retains its specific ownership contract.

[Library help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\lmx_ea_iswalnum`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82) | `int lmx_ea_iswalnum ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswalpha`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83) | `int lmx_ea_iswalpha ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswblank`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84) | `int lmx_ea_iswblank ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswcntrl`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85) | `int lmx_ea_iswcntrl ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswdigit`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86) | `int lmx_ea_iswdigit ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswgraph`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87) | `int lmx_ea_iswgraph ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswlower`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88) | `int lmx_ea_iswlower ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswprint`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89) | `int lmx_ea_iswprint ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswpunct`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90) | `int lmx_ea_iswpunct ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswspace`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91) | `int lmx_ea_iswspace ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswupper`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92) | `int lmx_ea_iswupper ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_iswxdigit`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93) | `int lmx_ea_iswxdigit ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_towlower`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94) | `lmx_ea_wint_t lmx_ea_towlower ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_towupper`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95) | `lmx_ea_wint_t lmx_ea_towupper ( lmx_ea_wint_t codepoint )` |
| [`text\unicode\lmx_ea_wcswidth`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97) | `int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )` |
| [`text\unicode\lmx_ea_wcwidth`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96) | `int lmx_ea_wcwidth ( lmx_ea_wchar_t codepoint )` |

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\gb_utf8_codepoint_size`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1414) | `GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )` |
| [`text\unicode\gb_utf8_decode`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1413) | `GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )` |
| [`text\unicode\gb_utf8_encode_rune`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1415) | `GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )` |
| [`text\unicode\gb_utf8_strlen`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1403) | `GB_DEF isize gb_utf8_strlen ( u8 const * str )` |
| [`text\unicode\gb_utf8_strnlen`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1404) | `GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )` |
| [`text\unicode\gb_utf8_to_ucs2`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1407) | `GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )` |
| [`text\unicode\gb_utf8_to_ucs2_buf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1409) | `GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )` |

<a id="library-netsurf-extra-libparserutils"></a>
## libparserutils

Decode character streams and resolve encoding names to their IANA MIB enum identifiers.

[Library help](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3) · [Operation catalog](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx)

### Example

Resolve UTF-8 to MIB enum 106.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libparserutils\capi_3cad491b1a01facf(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `alias` | Five readable ASCII bytes UTF-8. |
| `len` | `5` — Alias byte count, excluding any NUL. |

The example check expects: `106`.

[Example, result check and source references](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `parserutils/charset/codec.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_charset_codec_create`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L92) | `parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )` |
| [`text\unicode\parserutils_charset_codec_decode`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L111) | `parserutils_error parserutils_charset_codec_decode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )` |
| [`text\unicode\parserutils_charset_codec_destroy`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L95) | `parserutils_error parserutils_charset_codec_destroy ( parserutils_charset_codec * codec )` |
| [`text\unicode\parserutils_charset_codec_encode`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L105) | `parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )` |
| [`text\unicode\parserutils_charset_codec_reset`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L117) | `parserutils_error parserutils_charset_codec_reset ( parserutils_charset_codec * codec )` |
| [`text\unicode\parserutils_charset_codec_setopt`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/codec.h#L99) | `parserutils_error parserutils_charset_codec_setopt ( parserutils_charset_codec * codec , parserutils_charset_codec_opttype type , parserutils_charset_codec_optparams * params )` |

#### `parserutils/charset/mibenum.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_charset_mibenum_from_name`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/mibenum.h#L23) | `uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )` |
| [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/mibenum.h#L27) | `bool parserutils_charset_mibenum_is_unicode ( uint16_t mibenum )` |
| [`text\unicode\parserutils_charset_mibenum_to_name`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/mibenum.h#L25) | `const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )` |

#### `parserutils/charset/utf16.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L31) | `parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )` |
| [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L26) | `parserutils_error parserutils_charset_utf16_from_ucs4 ( uint32_t ucs4 , uint8_t * s , size_t * len )` |
| [`text\unicode\parserutils_charset_utf16_length`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L29) | `parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )` |
| [`text\unicode\parserutils_charset_utf16_next`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L36) | `parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )` |
| [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L39) | `parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )` |
| [`text\unicode\parserutils_charset_utf16_prev`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L34) | `parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )` |
| [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf16.h#L24) | `parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )` |

#### `parserutils/charset/utf8.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L31) | `parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )` |
| [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L26) | `parserutils_error parserutils_charset_utf8_from_ucs4 ( uint32_t ucs4 , uint8_t * * s , size_t * len )` |
| [`text\unicode\parserutils_charset_utf8_length`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L29) | `parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )` |
| [`text\unicode\parserutils_charset_utf8_next`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L36) | `parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )` |
| [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L39) | `parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )` |
| [`text\unicode\parserutils_charset_utf8_prev`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L34) | `parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )` |
| [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/charset/utf8.h#L24) | `parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )` |

#### `parserutils/errors.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_error_from_string`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/errors.h#L33) | `parserutils_error parserutils_error_from_string ( const char * str , size_t len )` |
| [`text\unicode\parserutils_error_to_string`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/errors.h#L31) | `const char * parserutils_error_to_string ( parserutils_error error )` |

#### `parserutils/input/inputstream.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_inputstream_advance`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L151) | Advance the stream's current position `static inline void parserutils_inputstream_advance ( parserutils_inputstream * stream , size_t bytes )` |
| [`text\unicode\parserutils_inputstream_append`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L57) | `parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )` |
| [`text\unicode\parserutils_inputstream_change_charset`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L175) | `parserutils_error parserutils_inputstream_change_charset ( parserutils_inputstream * stream , const char * enc , uint32_t source )` |
| [`text\unicode\parserutils_inputstream_create`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L49) | `parserutils_error parserutils_inputstream_create ( const char * enc , uint32_t encsrc , parserutils_charset_detect_func csdetect , parserutils_inputstream * * stream )` |
| [`text\unicode\parserutils_inputstream_destroy`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L53) | `parserutils_error parserutils_inputstream_destroy ( parserutils_inputstream * stream )` |
| [`text\unicode\parserutils_inputstream_insert`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L61) | `parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )` |
| [`text\unicode\parserutils_inputstream_peek`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L91) | Look at the character in the stream that starts at offset bytes from the cursor `static inline parserutils_error parserutils_inputstream_peek ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )` |
| [`text\unicode\parserutils_inputstream_peek_slow`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L66) | `parserutils_error parserutils_inputstream_peek_slow ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )` |
| [`text\unicode\parserutils_inputstream_read_charset`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/input/inputstream.h#L172) | `const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )` |

#### `parserutils/utils/buffer.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_buffer_append`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L31) | `parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )` |
| [`text\unicode\parserutils_buffer_appendv`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L33) | `parserutils_error parserutils_buffer_appendv ( parserutils_buffer * buffer , size_t count , ... )` |
| [`text\unicode\parserutils_buffer_create`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L28) | `parserutils_error parserutils_buffer_create ( parserutils_buffer * * buffer )` |
| [`text\unicode\parserutils_buffer_destroy`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L29) | `parserutils_error parserutils_buffer_destroy ( parserutils_buffer * buffer )` |
| [`text\unicode\parserutils_buffer_discard`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L37) | `parserutils_error parserutils_buffer_discard ( parserutils_buffer * buffer , size_t offset , size_t len )` |
| [`text\unicode\parserutils_buffer_grow`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L40) | `parserutils_error parserutils_buffer_grow ( parserutils_buffer * buffer )` |
| [`text\unicode\parserutils_buffer_insert`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L35) | `parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )` |
| [`text\unicode\parserutils_buffer_randomise`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/buffer.h#L42) | `parserutils_error parserutils_buffer_randomise ( parserutils_buffer * buffer )` |

#### `parserutils/utils/stack.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_stack_create`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/stack.h#L24) | `parserutils_error parserutils_stack_create ( size_t item_size , size_t chunk_size , parserutils_stack * * stack )` |
| [`text\unicode\parserutils_stack_destroy`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/stack.h#L26) | `parserutils_error parserutils_stack_destroy ( parserutils_stack * stack )` |
| [`text\unicode\parserutils_stack_get_current`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/stack.h#L32) | `void * parserutils_stack_get_current ( parserutils_stack * stack )` |
| [`text\unicode\parserutils_stack_pop`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/stack.h#L30) | `parserutils_error parserutils_stack_pop ( parserutils_stack * stack , void * item )` |
| [`text\unicode\parserutils_stack_push`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/stack.h#L28) | `parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )` |

#### `parserutils/utils/vector.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\parserutils_vector_append`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L28) | `parserutils_error parserutils_vector_append ( parserutils_vector * vector , void * item )` |
| [`text\unicode\parserutils_vector_clear`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L30) | `parserutils_error parserutils_vector_clear ( parserutils_vector * vector )` |
| [`text\unicode\parserutils_vector_create`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L24) | `parserutils_error parserutils_vector_create ( size_t item_size , size_t chunk_size , parserutils_vector * * vector )` |
| [`text\unicode\parserutils_vector_destroy`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L26) | `parserutils_error parserutils_vector_destroy ( parserutils_vector * vector )` |
| [`text\unicode\parserutils_vector_get_length`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L32) | `parserutils_error parserutils_vector_get_length ( parserutils_vector * vector , size_t * length )` |
| [`text\unicode\parserutils_vector_iterate`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L34) | `const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )` |
| [`text\unicode\parserutils_vector_peek`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L36) | `const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )` |
| [`text\unicode\parserutils_vector_remove_last`](../../third_party/lmx_c99_compact/vendor/libparserutils/include/parserutils/utils/vector.h#L31) | `parserutils_error parserutils_vector_remove_last ( parserutils_vector * vector )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\apr_xlate_close`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156) | Close a codepage translation handle. `APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )` |
| [`text\unicode\apr_xlate_conv_buffer`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117) | Convert a buffer of text from one codepage to another. `APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )` |
| [`text\unicode\apr_xlate_conv_byte`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146) | Convert a single-byte character from one charset to another. `APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )` |
| [`text\unicode\apr_xlate_conv_char`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134) | The purpose of apr\_xlate\_conv\_char is to translate one character at a time. `APU_DECLARE ( apr_status_t ) apr_xlate_conv_char ( apr_xlate_t * convset , char inchar , char outchar )` |
| [`text\unicode\apr_xlate_open`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66) | Set up for converting text from one charset to another. `APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )` |
| [`text\unicode\apr_xlate_sb_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93) | Find out whether or not the specified conversion is single-byte-only. `APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\SDL_StepBackUTF8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4061) | Decode a UTF-8 string in reverse, one Unicode codepoint at a time. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_StepBackUTF8 ( const char * start , const char * * pstr )` |
| [`text\unicode\SDL_StepUTF8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4030) | Decode a UTF-8 string, one Unicode codepoint at a time. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_StepUTF8 ( const char * * pstr , size_t * pslen )` |
| [`text\unicode\SDL_UCS4ToUTF8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4090) | Convert a single Unicode codepoint to UTF-8. `extern SDL_DECLSPEC char * SDLCALL SDL_UCS4ToUTF8 ( Uint32 codepoint , char * dst )` |
| [`text\unicode\SDL_iconv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5891) | This function converts text between encodings, reading from and writing to a buffer. `extern SDL_DECLSPEC size_t SDLCALL SDL_iconv ( SDL_iconv_t cd , const char * * inbuf , size_t * inbytesleft , char * * outbuf , size_t * outbytesleft )` |
| [`text\unicode\SDL_iconv_close`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5851) | This function frees a context used for character set conversion. `extern SDL_DECLSPEC int SDLCALL SDL_iconv_close ( SDL_iconv_t cd )` |
| [`text\unicode\SDL_iconv_open`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5834) | This function allocates a context for the specified character set conversion. `extern SDL_DECLSPEC SDL_iconv_t SDLCALL SDL_iconv_open ( const char * tocode , const char * fromcode )` |
| [`text\unicode\SDL_iconv_string`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5928) | Helper function to convert a string's encoding in one call. `extern SDL_DECLSPEC char * SDLCALL SDL_iconv_string ( const char * tocode , const char * fromcode , const char * inbuf , size_t inbytesleft )` |
| [`text\unicode\SDL_utf8strlcpy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3118) | Copy an UTF-8 string. `extern SDL_DECLSPEC size_t SDLCALL SDL_utf8strlcpy ( SDL_OUT_Z_CAP ( dst_bytes ) char * dst , const char * src , size_t dst_bytes )` |
| [`text\unicode\SDL_utf8strlen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3419) | Count the number of codepoints in a UTF-8 string. `extern SDL_DECLSPEC size_t SDLCALL SDL_utf8strlen ( const char * str )` |
| [`text\unicode\SDL_utf8strnlen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3452) | Count the number of codepoints in a UTF-8 string, up to n bytes. `extern SDL_DECLSPEC size_t SDLCALL SDL_utf8strnlen ( const char * str , size_t bytes )` |
| [`text\unicode\SDL_wcscasecmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2948) | Compare two null-terminated wide strings, case-insensitively. `extern SDL_DECLSPEC int SDLCALL SDL_wcscasecmp ( const wchar_t * str1 , const wchar_t * str2 )` |
| [`text\unicode\SDL_wcscmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2887) | Compare two null-terminated wide strings. `extern SDL_DECLSPEC int SDLCALL SDL_wcscmp ( const wchar_t * str1 , const wchar_t * str2 )` |
| [`text\unicode\SDL_wcsdup`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2823) | Allocate a copy of a wide string. `extern SDL_DECLSPEC wchar_t * SDLCALL SDL_wcsdup ( const wchar_t * wstr )` |
| [`text\unicode\SDL_wcslcat`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2805) | `extern SDL_DECLSPEC size_t SDLCALL SDL_wcslcat ( SDL_INOUT_Z_CAP ( maxlen ) wchar_t * dst , const wchar_t * src , size_t maxlen )` |
| [`text\unicode\SDL_wcslcpy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2776) | Copy a wide string. `extern SDL_DECLSPEC size_t SDLCALL SDL_wcslcpy ( SDL_OUT_Z_CAP ( maxlen ) wchar_t * dst , const wchar_t * src , size_t maxlen )` |
| [`text\unicode\SDL_wcslen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2718) | This works exactly like wcslen() but doesn't require access to a C runtime. `extern SDL_DECLSPEC size_t SDLCALL SDL_wcslen ( const wchar_t * wstr )` |
| [`text\unicode\SDL_wcsncasecmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2990) | Compare two wide strings, case-insensitively, up to a number of wchar\_t. `extern SDL_DECLSPEC int SDLCALL SDL_wcsncasecmp ( const wchar_t * str1 , const wchar_t * str2 , size_t maxlen )` |
| [`text\unicode\SDL_wcsncmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2918) | Compare two wide strings up to a number of wchar\_t values. `extern SDL_DECLSPEC int SDLCALL SDL_wcsncmp ( const wchar_t * str1 , const wchar_t * str2 , size_t maxlen )` |
| [`text\unicode\SDL_wcsnlen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2749) | This works exactly like wcsnlen() but doesn't require access to a C runtime. `extern SDL_DECLSPEC size_t SDLCALL SDL_wcsnlen ( const wchar_t * wstr , size_t maxlen )` |
| [`text\unicode\SDL_wcsnstr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2868) | Search a wide string, up to n wide chars, for the first instance of a specific substring. `extern SDL_DECLSPEC wchar_t * SDLCALL SDL_wcsnstr ( const wchar_t * haystack , const wchar_t * needle , size_t maxlen )` |
| [`text\unicode\SDL_wcsstr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2843) | Search a wide string for the first instance of a specific substring. `extern SDL_DECLSPEC wchar_t * SDLCALL SDL_wcsstr ( const wchar_t * haystack , const wchar_t * needle )` |
| [`text\unicode\SDL_wcstol`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3017) | Parse a \`long\` from a wide string. `extern SDL_DECLSPEC long SDLCALL SDL_wcstol ( const wchar_t * str , wchar_t * * endp , int base )` |

<a id="library-text-hash-extra-libunibreak"></a>
## libunibreak

Unicode line, word and grapheme breaking helpers expose break classes rather than inserting bytes into text.

[Library help](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3) · [Operation catalog](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx)

### Example

Check that a line break is prohibited between the two ordinary Latin letters a and b.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libunibreak\capi_2478e5bc67112c89(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_char1` | `97` — First Unicode scalar value, U+0061. |
| `arg_char2` | `98` — Second Unicode scalar value, U+0062. |
| `arg_lang` | An admitted null language pointer for the default Unicode behavior. |

Conditions of this example:

- Use this pairwise helper only for the simple two-letter case. Context-sensitive sequences should use set\_linebreaks\_utf8/utf16/utf32 over the full text.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `libunibreak/src/graphemebreak.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\init_graphemebreak`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/graphemebreak.h#L61) | `void init_graphemebreak ( void )` |
| [`text\unicode\set_graphemebreaks_utf16`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/graphemebreak.h#L64) | `void set_graphemebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_graphemebreaks_utf32`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/graphemebreak.h#L66) | `void set_graphemebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_graphemebreaks_utf8`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/graphemebreak.h#L62) | `void set_graphemebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )` |

#### `libunibreak/src/linebreak.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\init_linebreak`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L65) | `void init_linebreak ( void )` |
| [`text\unicode\is_line_breakable`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L76) | `int is_line_breakable ( utf32_t char1 , utf32_t char2 , const char * lang )` |
| [`text\unicode\set_linebreaks_utf16`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L68) | `void set_linebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_linebreaks_utf16_per_code_point`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L74) | `size_t set_linebreaks_utf16_per_code_point ( const utf16_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_linebreaks_utf32`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L70) | `void set_linebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_linebreaks_utf8`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L66) | `void set_linebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_linebreaks_utf8_per_code_point`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/linebreak.h#L72) | `size_t set_linebreaks_utf8_per_code_point ( const utf8_t * s , size_t len , const char * lang , char * brks )` |

#### `libunibreak/src/unibreakdef.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\ub_bsearch`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/unibreakdef.h#L65) | `inline const void * ub_bsearch ( utf32_t ch , const void * ptr , size_t count , size_t size )` |
| [`text\unicode\ub_get_next_char_utf16`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/unibreakdef.h#L62) | `utf32_t ub_get_next_char_utf16 ( const void * sv , size_t len , size_t * ip )` |
| [`text\unicode\ub_get_next_char_utf32`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/unibreakdef.h#L63) | `utf32_t ub_get_next_char_utf32 ( const void * sv , size_t len , size_t * ip )` |
| [`text\unicode\ub_get_next_char_utf8`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/unibreakdef.h#L61) | `utf32_t ub_get_next_char_utf8 ( const void * sv , size_t len , size_t * ip )` |

#### `libunibreak/src/wordbreak.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\unicode\init_wordbreak`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/wordbreak.h#L64) | `void init_wordbreak ( void )` |
| [`text\unicode\set_wordbreaks_utf16`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/wordbreak.h#L67) | `void set_wordbreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_wordbreaks_utf32`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/wordbreak.h#L69) | `void set_wordbreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )` |
| [`text\unicode\set_wordbreaks_utf8`](../../third_party/lmx_c99_compact/vendor/libunibreak/src/wordbreak.h#L65) | `void set_wordbreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )` |

[All operator groups](../operators.en.md)
