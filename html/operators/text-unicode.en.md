# Unicode text

Unicode text — the Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\unicode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| LibParserUtils | [Help](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3) | Encodings, streaming conversions and buffers for text processing. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | UTF-8 traversal, encoding conversion and wide-string operations. |
| libunibreak | [Help](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3) | Unicode line, word and grapheme breaking helpers expose break classes rather than inserting bytes into text. |

## Contents

- [Encoding and decoding](#purpose-conversion)
- [Case and comparison](#purpose-normalization)
- [Character properties](#purpose-properties)
- [String operations](#purpose-strings)

<a id="purpose-conversion"></a>
## Encoding and decoding

Decoding obtains a code point from bytes; encoding performs the reverse conversion. A streaming codec keeps state between chunks; input and output sizes use the units defined by that interface.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `source`, `dest`, `codec`, `ucs4`, `codepoint` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `sourcelen`, `destlen` | Input/output ranges and remaining byte counts. Iconv advances pointers and updates remaining lengths as it converts; cd retains state between chunks. |

- [`text\unicode\gb_utf8_decode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6253)
- [`text\unicode\gb_utf8_encode_rune`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6267)
- [`text\unicode\gb_utf8_to_ucs2`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6305)
- [`text\unicode\gb_utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6319)
- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L622)
- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L650)
- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L814)
- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L914)
- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1207)

<a id="purpose-normalization"></a>
## Case and comparison

Case-insensitive comparison and case conversion operate on wide characters and strings. The iswlower and iswupper predicates identify character case; towlower and towupper convert it.

| Arguments | Meaning and use |
| --- | --- |
| `codepoint` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `codepoint`, `str1`, `str2`, `maxlen` | Two wide strings with a comparison bound, or one wide character for case testing/conversion. |

- [`text\unicode\SDL_wcscasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58666) — Compare two null-terminated wide strings, case-insensitively.
- [`text\unicode\SDL_wcsncasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58744) — Compare two wide strings, case-insensitively, up to a number of wchar_t.
- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L901)
- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L949)
- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1415)
- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1427)

<a id="purpose-properties"></a>
## Character properties

Code-point properties and grapheme, word and line boundaries answer different questions. Breaking algorithms return boundary classes; encoding facilities determine how source bytes are read.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |

- [`text\unicode\apr_xlate_conv_char`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7002) — The purpose of apr_xlate_conv_char is to translate one character at a time.
- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L156)
- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L841)
- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L877)
- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L937)
- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L961)
- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1439)
- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1452)
- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L609)
- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L638)
- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L666)
- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L678)
- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L692)
- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L705)
- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L717)
- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L729)
- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L742)
- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L756)
- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L770)
- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L785)
- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L800)
- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L829)
- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L842)
- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L856)
- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L870)
- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L885)
- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L900)
- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L981)
- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1066)
- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L187)
- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L202)
- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L217)
- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L367)
- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L381)
- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L395)

<a id="example-capi_3cad491b1a01facf"></a>
### Example: `text\unicode\parserutils_charset_mibenum_from_name`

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

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L64)

<a id="purpose-strings"></a>
## String operations

UTF-8 traversal moves by code points while retaining byte positions. iconv converts between encodings; stream buffers and vectors hold intermediate text-processing data.

### Encoding conversion

| Arguments | Meaning and use |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Input/output ranges and remaining byte counts. Iconv advances pointers and updates remaining lengths as it converts; cd retains state between chunks. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Target/source encoding names or a converter set; dst receives an encoded code point in the corresponding helpers. |

- [`text\unicode\SDL_UCS4ToUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56370) — Convert a single Unicode codepoint to UTF-8.
- [`text\unicode\SDL_iconv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57698) — This function converts text between encodings, reading from and writing to a buffer.
- [`text\unicode\SDL_iconv_close`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57714) — This function frees a context used for character set conversion.
- [`text\unicode\SDL_iconv_open`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57726) — This function allocates a context for the specified character set conversion.
- [`text\unicode\SDL_iconv_string`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57739) — Helper function to convert a string's encoding in one call.
- [`text\unicode\apr_xlate_conv_buffer`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6973) — Convert a buffer of text from one codepage to another.
- [`text\unicode\apr_xlate_conv_byte`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6989) — Convert a single-byte character from one charset to another.

### UTF-8 traversal and lengths

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `dst` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `lang`, `brks`, `maxlen` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Current string pointer/remainder, starting position or destination capacity. Names containing bytes explicitly count bytes; wstr supplies a wide string. |

- [`text\unicode\SDL_StepBackUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56022) — Decode a UTF-8 string in reverse, one Unicode codepoint at a time.
- [`text\unicode\SDL_StepUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56035) — Decode a UTF-8 string, one Unicode codepoint at a time.
- [`text\unicode\SDL_utf8strlcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58569) — Copy an UTF-8 string.
- [`text\unicode\SDL_utf8strlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58583) — Count the number of codepoints in a UTF-8 string.
- [`text\unicode\SDL_utf8strnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58595) — Count the number of codepoints in a UTF-8 string, up to n bytes.
- [`text\unicode\SDL_wcslen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58732) — This works exactly like wcslen() but doesn't require access to a C runtime.
- [`text\unicode\SDL_wcsnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58772) — This works exactly like wcsnlen() but doesn't require access to a C runtime.
- [`text\unicode\gb_utf8_codepoint_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6240)
- [`text\unicode\gb_utf8_strlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6280)
- [`text\unicode\gb_utf8_strnlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6292)
- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L277)
- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L292)
- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L337)

### Stream buffers and vectors

| Arguments | Meaning and use |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | A stream buffer/vector and appended data/length. Item_size sets element size and chunk_size allocation growth; enc/csdetect controls encoding detection. |

- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L504)
- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L518)
- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L532)
- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L544)
- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L556)
- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L570)
- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L582)
- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L597)
- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L954) — Advance the stream's current position
- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L967)
- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L995)
- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1010)
- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1022)
- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1036) — Look at the character in the stream that starts at offset bytes from the cursor
- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1051)
- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1143)
- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1156)
- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1168)
- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1182)
- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1194)
- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1220)
- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1233)

### Wide strings and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | An element stack, wide strings for comparison/search or numeric parsing settings. Endp receives the number’s end; topage/frompage selects code pages. |

- [`text\unicode\SDL_wcscmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58679) — Compare two null-terminated wide strings.
- [`text\unicode\SDL_wcsdup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58692) — Allocate a copy of a wide string.
- [`text\unicode\SDL_wcslcat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58704)
- [`text\unicode\SDL_wcslcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58718) — Copy a wide string.
- [`text\unicode\SDL_wcsncmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58758) — Compare two wide strings up to a number of wchar_t values.
- [`text\unicode\SDL_wcsnstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58785) — Search a wide string, up to n wide chars, for the first instance of a specific substring.
- [`text\unicode\SDL_wcsstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58799) — Search a wide string for the first instance of a specific substring.
- [`text\unicode\SDL_wcstol`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58812) — Parse a `long` from a wide string.
- [`text\unicode\apr_xlate_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6961) — Close a codepage translation handle.
- [`text\unicode\apr_xlate_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7016) — Set up for converting text from one charset to another.
- [`text\unicode\apr_xlate_sb_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7031) — Find out whether or not the specified conversion is single-byte-only.
- [`text\unicode\init_linebreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L161)
- [`text\unicode\init_wordbreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L166)
- [`text\unicode\is_line_breakable`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L173)
- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L829)
- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L853)
- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L865)
- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L889)
- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L913)
- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L925)
- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L929)
- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L942)
- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1079)
- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1093)
- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1105)
- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1117)
- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1130)
- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L232)
- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L247)
- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L262)
- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L307)
- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L322)
- [`text\unicode\ub_bsearch`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L352)

<a id="example-capi_2478e5bc67112c89"></a>
#### Example: `text\unicode\is_line_breakable`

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

- Use this pairwise helper only for the simple two-letter case. Context-sensitive sequences should use set_linebreaks_utf8/utf16/utf32 over the full text.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L69)

[All operator groups](../operators.en.md)
