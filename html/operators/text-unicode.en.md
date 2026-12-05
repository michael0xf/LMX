# Unicode text

Unicode text — the Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak and SDL 3 libraries.

[All operator groups](../operators.en.md)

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

- `text\unicode\gb_utf8_decode`
- `text\unicode\gb_utf8_encode_rune`
- `text\unicode\gb_utf8_to_ucs2`
- `text\unicode\gb_utf8_to_ucs2_buf`
- `text\unicode\parserutils_charset_codec_decode`
- `text\unicode\parserutils_charset_codec_encode`
- `text\unicode\parserutils_charset_utf16_to_ucs4`
- `text\unicode\parserutils_charset_utf8_to_ucs4`
- `text\unicode\parserutils_vector_iterate`

<a id="purpose-normalization"></a>
## Case and comparison

Case-insensitive comparison and case conversion operate on wide characters and strings. The iswlower and iswupper predicates identify character case; towlower and towupper convert it.

- `text\unicode\SDL_wcscasecmp` — Compare two null-terminated wide strings, case-insensitively.
- `text\unicode\SDL_wcsncasecmp` — Compare two wide strings, case-insensitively, up to a number of wchar_t.
- `text\unicode\lmx_ea_iswlower`
- `text\unicode\lmx_ea_iswupper`
- `text\unicode\lmx_ea_towlower`
- `text\unicode\lmx_ea_towupper`

<a id="purpose-properties"></a>
## Character properties

Code-point properties and grapheme, word and line boundaries answer different questions. Breaking algorithms return boundary classes; encoding facilities determine how source bytes are read.

- `text\unicode\apr_xlate_conv_char` — The purpose of apr_xlate_conv_char is to translate one character at a time.
- `text\unicode\init_graphemebreak`
- `text\unicode\lmx_ea_iswalpha`
- `text\unicode\lmx_ea_iswdigit`
- `text\unicode\lmx_ea_iswspace`
- `text\unicode\lmx_ea_iswxdigit`
- `text\unicode\lmx_ea_wcswidth`
- `text\unicode\lmx_ea_wcwidth`
- `text\unicode\parserutils_charset_codec_create`
- `text\unicode\parserutils_charset_codec_destroy`
- `text\unicode\parserutils_charset_codec_reset`
- `text\unicode\parserutils_charset_codec_setopt`
- `text\unicode\parserutils_charset_mibenum_from_name`
- `text\unicode\parserutils_charset_mibenum_is_unicode`
- `text\unicode\parserutils_charset_mibenum_to_name`
- `text\unicode\parserutils_charset_utf16_char_byte_length`
- `text\unicode\parserutils_charset_utf16_from_ucs4`
- `text\unicode\parserutils_charset_utf16_length`
- `text\unicode\parserutils_charset_utf16_next`
- `text\unicode\parserutils_charset_utf16_next_paranoid`
- `text\unicode\parserutils_charset_utf16_prev`
- `text\unicode\parserutils_charset_utf8_char_byte_length`
- `text\unicode\parserutils_charset_utf8_from_ucs4`
- `text\unicode\parserutils_charset_utf8_length`
- `text\unicode\parserutils_charset_utf8_next`
- `text\unicode\parserutils_charset_utf8_next_paranoid`
- `text\unicode\parserutils_charset_utf8_prev`
- `text\unicode\parserutils_inputstream_change_charset`
- `text\unicode\parserutils_inputstream_read_charset`
- `text\unicode\set_graphemebreaks_utf16`
- `text\unicode\set_graphemebreaks_utf32`
- `text\unicode\set_graphemebreaks_utf8`
- `text\unicode\ub_get_next_char_utf16`
- `text\unicode\ub_get_next_char_utf32`
- `text\unicode\ub_get_next_char_utf8`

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

- `text\unicode\SDL_UCS4ToUTF8` — Convert a single Unicode codepoint to UTF-8.
- `text\unicode\SDL_iconv` — This function converts text between encodings, reading from and writing to a buffer.
- `text\unicode\SDL_iconv_close` — This function frees a context used for character set conversion.
- `text\unicode\SDL_iconv_open` — This function allocates a context for the specified character set conversion.
- `text\unicode\SDL_iconv_string` — Helper function to convert a string's encoding in one call.
- `text\unicode\apr_xlate_conv_buffer` — Convert a buffer of text from one codepage to another.
- `text\unicode\apr_xlate_conv_byte` — Convert a single-byte character from one charset to another.

### UTF-8 traversal and lengths

- `text\unicode\SDL_StepBackUTF8` — Decode a UTF-8 string in reverse, one Unicode codepoint at a time.
- `text\unicode\SDL_StepUTF8` — Decode a UTF-8 string, one Unicode codepoint at a time.
- `text\unicode\SDL_utf8strlcpy` — Copy an UTF-8 string.
- `text\unicode\SDL_utf8strlen` — Count the number of codepoints in a UTF-8 string.
- `text\unicode\SDL_utf8strnlen` — Count the number of codepoints in a UTF-8 string, up to n bytes.
- `text\unicode\SDL_wcslen` — This works exactly like wcslen() but doesn't require access to a C runtime.
- `text\unicode\SDL_wcsnlen` — This works exactly like wcsnlen() but doesn't require access to a C runtime.
- `text\unicode\gb_utf8_codepoint_size`
- `text\unicode\gb_utf8_strlen`
- `text\unicode\gb_utf8_strnlen`
- `text\unicode\set_linebreaks_utf8`
- `text\unicode\set_linebreaks_utf8_per_code_point`
- `text\unicode\set_wordbreaks_utf8`

### Stream buffers and vectors

- `text\unicode\parserutils_buffer_append`
- `text\unicode\parserutils_buffer_appendv`
- `text\unicode\parserutils_buffer_create`
- `text\unicode\parserutils_buffer_destroy`
- `text\unicode\parserutils_buffer_discard`
- `text\unicode\parserutils_buffer_grow`
- `text\unicode\parserutils_buffer_insert`
- `text\unicode\parserutils_buffer_randomise`
- `text\unicode\parserutils_inputstream_advance` — Advance the stream's current position
- `text\unicode\parserutils_inputstream_append`
- `text\unicode\parserutils_inputstream_create`
- `text\unicode\parserutils_inputstream_destroy`
- `text\unicode\parserutils_inputstream_insert`
- `text\unicode\parserutils_inputstream_peek` — Look at the character in the stream that starts at offset bytes from the cursor
- `text\unicode\parserutils_inputstream_peek_slow`
- `text\unicode\parserutils_vector_append`
- `text\unicode\parserutils_vector_clear`
- `text\unicode\parserutils_vector_create`
- `text\unicode\parserutils_vector_destroy`
- `text\unicode\parserutils_vector_get_length`
- `text\unicode\parserutils_vector_peek`
- `text\unicode\parserutils_vector_remove_last`

### Wide strings and supporting operations

- `text\unicode\SDL_wcscmp` — Compare two null-terminated wide strings.
- `text\unicode\SDL_wcsdup` — Allocate a copy of a wide string.
- `text\unicode\SDL_wcslcat`
- `text\unicode\SDL_wcslcpy` — Copy a wide string.
- `text\unicode\SDL_wcsncmp` — Compare two wide strings up to a number of wchar_t values.
- `text\unicode\SDL_wcsnstr` — Search a wide string, up to n wide chars, for the first instance of a specific substring.
- `text\unicode\SDL_wcsstr` — Search a wide string for the first instance of a specific substring.
- `text\unicode\SDL_wcstol` — Parse a `long` from a wide string.
- `text\unicode\apr_xlate_close` — Close a codepage translation handle.
- `text\unicode\apr_xlate_open` — Set up for converting text from one charset to another.
- `text\unicode\apr_xlate_sb_get` — Find out whether or not the specified conversion is single-byte-only.
- `text\unicode\init_linebreak`
- `text\unicode\init_wordbreak`
- `text\unicode\is_line_breakable`
- `text\unicode\lmx_ea_iswalnum`
- `text\unicode\lmx_ea_iswblank`
- `text\unicode\lmx_ea_iswcntrl`
- `text\unicode\lmx_ea_iswgraph`
- `text\unicode\lmx_ea_iswprint`
- `text\unicode\lmx_ea_iswpunct`
- `text\unicode\parserutils_error_from_string`
- `text\unicode\parserutils_error_to_string`
- `text\unicode\parserutils_stack_create`
- `text\unicode\parserutils_stack_destroy`
- `text\unicode\parserutils_stack_get_current`
- `text\unicode\parserutils_stack_pop`
- `text\unicode\parserutils_stack_push`
- `text\unicode\set_linebreaks_utf16`
- `text\unicode\set_linebreaks_utf16_per_code_point`
- `text\unicode\set_linebreaks_utf32`
- `text\unicode\set_wordbreaks_utf16`
- `text\unicode\set_wordbreaks_utf32`
- `text\unicode\ub_bsearch`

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
