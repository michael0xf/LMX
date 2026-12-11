# Unicode text

Unicode text — the Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak and SDL 3 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\unicode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9778) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9930) | Memory, strings, containers, files and system services. |
| LibParserUtils | [Help](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10079) | Encodings, streaming conversions and buffers for text processing. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9624) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L11298) | UTF-8 traversal, encoding conversion and wide-string operations. |
| libunibreak | [Help](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10989) | Unicode line, word and grapheme breaking helpers expose break classes rather than inserting bytes into text. |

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

- [`text\unicode\utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L10000)

  **Call shape [`gb_utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L10000):**

  ```lm2
  text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
  ```

  **Implementation in header:** [gb.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6894)

  Source: [gb.h:1413](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9b8bf49592e22b60).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_decode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

- [`text\unicode\utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L10012)

  **Call shape [`gb_utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L10012):**

  ```lm2
  text\unicode\gb\utf8_encode_rune(input_buf input_r)
  ```

  **Implementation in header:** [gb.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6967)

  Source: [gb.h:1415](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8527b4eb59ec7881).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_encode_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

- [`text\unicode\utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9963)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9963):**

  ```lm2
  text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Windows UTF-8 Handling

  </details>

  **Implementation in header:** [gb.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6746)

  Source: [gb.h:6739](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6739) · [gb.h:1407](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_06ef0a0dbb1f479c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_to_ucs2](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

- [`text\unicode\utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L10032)

  **Call shape [`gb_utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L10032):**

  ```lm2
  text\unicode\gb\utf8_to_ucs2_buf(input_str)
  ```

  **Implementation in header:** [gb.h:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6849)

  Source: [gb.h:1409](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e69b748cc1d51c04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_to_ucs2_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10397)

  Decode a chunk of data in a codec's charset into UCS-4

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  source, sourcelen, dest and destlen will be updated appropriately on exit

  Call this with a source length of 0 to flush any buffers.

  **Call shape [`parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10397):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  **C implementation:** [codec.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-163)

  Source: [codec.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L149) · [codec.h:110](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_c049d180df59dd7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10409)

  Encode a chunk of UCS-4 data into a codec's charset

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  source, sourcelen, dest and destlen will be updated appropriately on exit

  **Call shape [`parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10409):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  **C implementation:** [codec.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-136)

  Source: [codec.c:124](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L124) · [codec.h:104](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_7bd8f79ee87a27f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10215)

  Convert a UTF-16 sequence into a single UCS-4 character

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10215):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  **C implementation:** [utf16.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-27)

  Source: [utf16.c:18](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L18) · [utf16.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_f463b7e3aae915c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10225)

  Convert a UTF-8 multibyte sequence into a single UCS-4 character

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10225):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Encoding of UCS values outside the UTF-16 plane has been removed from
  RFC3629. This function conforms to RFC2279, however.

  </details>

  **C implementation:** [utf8.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-51)

  Source: [utf8.c:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L39) · [utf8.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_cd9cb5717e85bcd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

  <a id="scenario-more_data_parserutils_utf8"></a>
  **Convert a UTF-8 code point**

  Decode the two-byte letter λ to Unicode code point U+03BB and encode it back as UTF-8. Its byte length differs from its character count.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libparserutils.lm2"

  ParserutilsUtf8:
      return: int
      run:
          [2]uint8_t: input [0xce, 0xbb]
          [4]uint8_t: output
          uint32_t: codepoint 0
          size_t: length 0
          Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 2, @codepoint, @length) = ParserutilsNative\PARSERUTILS_OK())
          Standard\assert(codepoint = 0x03bb && length = 2)
          @uint8_t: cursor @output[0]
          length := 4
          Standard\assert(text\unicode\parserutils_charset_utf8_from_ucs4(codepoint, @cursor, @length) = ParserutilsNative\PARSERUTILS_OK())
          Standard\assert(cursor = @output[2])
          Standard\assert(length = 2 && Standard\memcmp(@input[0], @output[0], 2) = 0)
          Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 1, @codepoint, @length) = ParserutilsNative\PARSERUTILS_NEEDDATA())
          Standard\puts("UTF-8 lambda: U+03BB, 2 bytes; truncation detected")
          return: 0
  ```

  Both conversions consume two bytes. A truncated one-byte sequence returns NEEDDATA because the parser needs its remaining byte.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.lm3&lang=en&ref=main#line-1)

- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10326)

  Iterate over a vector

  **Result:** Pointer to current item, or NULL if no more

  **Call shape [`parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10326):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
  ```

  <a id="worked-capi_0682add936719ca5"></a>
  **LMX example · `parserutils_vector_iterate`**

  Save the address returned by `parserutils_vector_iterate` and check it before accessing the data.

  ```lm2
  const_void_ptr: address text\unicode\libparserutils\parserutils_vector_iterate(vector ctx)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  note: The value pointed to by `ctx` must be zero to begin the iteration.

  </details>

  **C implementation:** [vector.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-198)

  Source: [vector.c:189](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L189) · [vector.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_0682add936719ca5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_iterate](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)

<a id="purpose-normalization"></a>
## Case and comparison

Case-insensitive comparison and case conversion operate on wide characters and strings. The iswlower and iswupper predicates identify character case; towlower and towupper convert it.

| Arguments | Meaning and use |
| --- | --- |
| `codepoint` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `codepoint`, `str1`, `str2`, `maxlen` | Two wide strings with a comparison bound, or one wide character for case testing/conversion. |

- [`text\unicode\wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11381)

  Compare two null-terminated wide strings, case-insensitively.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11381):**

  ```lm2
  text\unicode\sdl\wcscasecmp(input_str1 input_str2)
  ```

  <a id="worked-capi_616a127f38ad2fd3"></a>
  **LMX example · `SDL_wcscasecmp`**

  Compare the wide command strings Open and OPEN ignoring case.

  ```lm2
  int: order text\unicode\sdl\wcscasecmp(typed command)
  int: recognized order = 0
  ```

  The strings compare equal and the command is recognized.

  <details>
  <summary>Details from the library documentation</summary>

  This will work with Unicode strings, using a technique called
  "case-folding" to handle the vast majority of case-sensitive human
  languages regardless of system locale. It can deal with expanding values: a
  German Eszett character can compare against two ASCII 's' chars and be
  considered a match, for example. A notable exception: it does not handle
  the Turkish 'i' character; human language is complicated!

  Depending on your platform, "wchar_t" might be 2 bytes, and expected to be
  UTF-16 encoded (like Windows), or 4 bytes in UTF-32 format. Since this
  handles Unicode, it expects the string to be well-formed and not a
  null-terminated string of arbitrary bytes. Characters that are not valid
  UTF-16 (or UTF-32) are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), which is to say two strings of random bits may turn out to
  match if they convert to the same amount of replacement characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-877)

  Source: [SDL_stdinc.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2920) · [SDL_stdinc.h:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_616a127f38ad2fd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcscasecmp](https://wiki.libsdl.org/SDL3/SDL_wcscasecmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11538)

  Compare two wide strings, case-insensitively, up to a number of wchar_t.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11538):**

  ```lm2
  text\unicode\sdl\wcsncasecmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will work with Unicode strings, using a technique called
  "case-folding" to handle the vast majority of case-sensitive human
  languages regardless of system locale. It can deal with expanding values: a
  German Eszett character can compare against two ASCII 's' chars and be
  considered a match, for example. A notable exception: it does not handle
  the Turkish 'i' character; human language is complicated!

  Depending on your platform, "wchar_t" might be 2 bytes, and expected to be
  UTF-16 encoded (like Windows), or 4 bytes in UTF-32 format. Since this
  handles Unicode, it expects the string to be well-formed and not a
  null-terminated string of arbitrary bytes. Characters that are not valid
  UTF-16 (or UTF-32) are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), which is to say two strings of random bits may turn out to
  match if they convert to the same amount of replacement characters.

  Note that while this function might deal with variable-sized characters,
  `maxlen` specifies a _wchar_ limit! If the limit lands in the middle of a
  multi-byte UTF-16 sequence, it may convert a portion of the final character
  to one or more Unicode character U+FFFD (REPLACEMENT CHARACTER) so as not
  to overflow a buffer.

  `maxlen` specifies a maximum number of wchar_t values to compare; if the
  strings match to this number of wchar_t (or both have matched to a
  null-terminator character before this number of bytes), they will be
  considered equal.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-893)

  Source: [SDL_stdinc.h:2950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2950) · [SDL_stdinc.h:2990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2990)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a7acf6bc2849aae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsncasecmp](https://wiki.libsdl.org/SDL3/SDL_wcsncasecmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9870)

  **Call shape [`lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9870):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
  ```

  **C implementation:** [iswlower.c:3 (iswlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6d928da308b2070e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9890)

  **Call shape [`lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9890):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
  ```

  **C implementation:** [iswupper.c:3 (iswupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_882686ad9b257eb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9826)

  **Call shape [`lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9826):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
  ```

  **C implementation:** [towlower.c:4 (towlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=en#line-4)

  Source: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6802a02e168f542e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9831)

  **Call shape [`lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9831):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
  ```

  **C implementation:** [towupper.c:4 (towupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=en#line-4)

  Source: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4f3011b6e5f53d8c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-properties"></a>
## Character properties

Code-point properties and grapheme, word and line boundaries answer different questions. Breaking algorithms return boundary classes; encoding facilities determine how source bytes are read.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |

- [`text\unicode\xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9688)

  The purpose of apr_xlate_conv_char is to translate one character at a time. This needs to be written carefully so that it works with double-byte character sets.

  **Call shape [`apr_xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9688):**

  ```lm2
  text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
  ```

  Source: [apr_xlate.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L125) · [apr_xlate.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9932eefd88a9c5ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L11245)

  Initializes the wordbreak internals. It currently does nothing, but it may in the future.

  **Call shape [`init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L11245):**

  ```lm2
  text\unicode\libunibreak\init_graphemebreak()
  ```

  **C implementation:** [graphemebreak.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-77)

  Source: [graphemebreak.c:73](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L73) · [graphemebreak.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_b48deb2d01ed6ab5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9845)

  **Call shape [`lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9845):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
  ```

  **C implementation:** [iswalpha.c:7 (iswalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_948646d5de508299).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9860)

  **Call shape [`lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9860):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
  ```

  **C implementation:** [iswdigit.c:3 (iswdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_925fe7e90e803d0c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9885)

  **Call shape [`lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9885):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
  ```

  **C implementation:** [iswspace.c:8 (iswspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=en#line-8)

  Source: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c343c25b57e928b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9895)

  **Call shape [`lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9895):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
  ```

  **C implementation:** [iswxdigit.c:3 (iswxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_ba7b1015a91ce359).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9907)

  **Call shape [`lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9907):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
  ```

  **C implementation:** [wcswidth.c:3 (wcswidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6afd8f3ab868a826).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9806)

  **Call shape [`lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9806):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
  ```

  **C implementation:** [wcwidth.c:14 (wcwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=en#line-14)

  Source: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b60b4a06924be000).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L10102)

  Create a charset codec

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on bad parameters,
  PARSERUTILS_NOMEM on memory exhaustion,
  PARSERUTILS_BADENCODING on unsupported charset

  **Call shape [`parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L10102):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
  ```

  **C implementation:** [codec.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-38)

  Source: [codec.c:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L28) · [codec.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_04c781057d8334f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10790)

  Destroy a charset codec

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10790):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
  ```

  **C implementation:** [codec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-86)

  Source: [codec.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L80) · [codec.h:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_debcb3d5f7419d5a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10797)

  Reset a charset codec

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10797):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Clear a charset codec's encoding state

  </details>

  **C implementation:** [codec.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-182)

  Source: [codec.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L176) · [codec.h:116](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_4ddda6200d64308c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10425)

  Configure a charset codec

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10425):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
  ```

  **C implementation:** [codec.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=en#line-107)

  Source: [codec.c:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L99) · [codec.h:98](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_ef302159dd710cef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L10116)

  Convert an encoding alias to a MIB enum value

  **Result:** The MIB enum value, or 0 if not found

  **Call shape [`parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L10116):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve the MIB enum value assigned to an encoding name

  </details>

  **C implementation:** [aliases.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-107)

  Source: [aliases.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L100) · [mibenum.h:22](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_3cad491b1a01facf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10893)

  Determine if a MIB enum value represents a Unicode variant

  **Result:** true if a Unicode variant, false otherwise

  **Call shape [`parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10893):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Detect if a parserutils_charset is Unicode

  </details>

  **C implementation:** [aliases.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-147)

  Source: [aliases.c:141](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L141) · [mibenum.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_cdf1f7738e4412c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10882)

  Convert a MIB enum value into an encoding alias

  **Result:** Pointer to canonical name, or NULL if not found

  **Call shape [`parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10882):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
  ```

  <a id="worked-capi_6840abf2d887854c"></a>
  **LMX example · `parserutils_charset_mibenum_to_name`**

  Save the address returned by `parserutils_charset_mibenum_to_name` and check it before accessing the data.

  ```lm2
  const_char_ptr: address text\unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve the canonical name of an encoding from the MIB enum

  </details>

  **C implementation:** [aliases.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=en#line-127)

  Source: [aliases.c:121](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L121) · [mibenum.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_6840abf2d887854c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10164)

  Calculate the length (in bytes) of a UTF-16 character

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10164):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
  ```

  **C implementation:** [utf16.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-133)

  Source: [utf16.c:126](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L126) · [utf16.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_93f153b163b8b053).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10652)

  Convert a single UCS-4 character into a UTF-16 sequence

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10652):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
  ```

  **C implementation:** [utf16.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-70)

  Source: [utf16.c:62](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L62) · [utf16.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_26c262fad9d07c2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L10188)

  Calculate the length (in characters) of a bounded UTF-16 string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L10188):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
  ```

  **C implementation:** [utf16.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-102)

  Source: [utf16.c:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L94) · [utf16.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_4dea5386af0e80ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10268)

  Find next legal UTF-16 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10268):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
  ```

  **C implementation:** [utf16.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-186)

  Source: [utf16.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L176) · [utf16.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_160b021ed14ce03c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10278)

  Find next legal UTF-16 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10278):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  **C implementation:** [utf16.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-214)

  Source: [utf16.c:204](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L204) · [utf16.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_0452c044155478b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L10241)

  Find previous legal UTF-16 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L10241):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
  ```

  **C implementation:** [utf16.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=en#line-158)

  Source: [utf16.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L149) · [utf16.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_d47d8579e47d8dd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10172)

  Calculate the length (in bytes) of a UTF-8 character

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10172):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
  ```

  **C implementation:** [utf8.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-107)

  Source: [utf8.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L100) · [utf8.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_1463e704c4b4154e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10636)

  Convert a single UCS-4 character into a UTF-8 multibyte sequence

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10636):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Encoding of UCS values outside the UTF-16 plane has been removed from
  RFC3629. This function conforms to RFC2279, however.

  </details>

  **C implementation:** [utf8.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-72)

  Source: [utf8.c:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L61) · [utf8.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_adc30cec288227d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L10197)

  Calculate the length (in characters) of a bounded UTF-8 string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L10197):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
  ```

  **C implementation:** [utf8.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-90)

  Source: [utf8.c:82](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L82) · [utf8.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_2dff577fc7fcdab5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10288)

  Find next legal UTF-8 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10288):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
  ```

  **C implementation:** [utf8.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-146)

  Source: [utf8.c:136](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L136) · [utf8.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_2ae203aaf4047d5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10298)

  Find next legal UTF-8 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10298):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  **C implementation:** [utf8.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-166)

  Source: [utf8.c:156](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L156) · [utf8.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_8dd06372deeb00e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10250)

  Find previous legal UTF-8 char in string

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10250):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
  ```

  **C implementation:** [utf8.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=en#line-126)

  Source: [utf8.c:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L117) · [utf8.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_a13930b2a05273c6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10443)

  Change the document charset

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on invalid parameters,
  PARSERUTILS_INVALID if called after data has been read from stream,
  PARSERUTILS_BADENCODING if the encoding is unsupported,
  PARSERUTILS_NOMEM on memory exhaustion.

  **Call shape [`parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10443):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Change the source charset of the input stream

  </details>

  **C implementation:** [inputstream.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-321)

  Source: [inputstream.c:309](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L309) · [inputstream.h:174](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_b0ea4f7728cf491e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_change_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)

- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10482)

  Read the document charset

  **Result:** Pointer to charset name (constant; do not free)

  **Call shape [`parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10482):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read the source charset of the input stream

  </details>

  **C implementation:** [inputstream.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-292)

  Source: [inputstream.c:285](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L285) · [inputstream.h:171](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_b4999d551a756095).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_read_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)

- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11088)

  Sets the grapheme breaking information for a UTF-16 input string.

  **Call shape [`set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11088):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [graphemebreak.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-348)

  Source: [graphemebreak.c:335](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L335) · [graphemebreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_bb669dd7d9c42054).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11126)

  Sets the grapheme breaking information for a UTF-32 input string.

  **Call shape [`set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11126):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [graphemebreak.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-369)

  Source: [graphemebreak.c:356](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L356) · [graphemebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_984d1a666f433106).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11182)

  Sets the grapheme breaking information for a UTF-8 input string.

  **Call shape [`set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11182):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [graphemebreak.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-327)

  Source: [graphemebreak.c:314](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L314) · [graphemebreak.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_b891eef88b9d3255).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)

  <a id="scenario-more_data_unibreak_graphemes"></a>
  **Find user-perceived character boundaries**

  The letter a followed by a combining accent occupies three UTF-8 bytes but forms one user-perceived character, a grapheme cluster. Append b and locate the cluster boundaries.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/text_hash_extra_libunibreak.lm2"

  UnibreakGraphemes:
      return: int
      run:
          [4]uint8_t: characters ['a', 0xcc, 0x81, 'b']
          [4]char: marks
          text\unicode\init_graphemebreak()
          text\unicode\set_graphemebreaks_utf8(@characters[0], 4, 0, @marks[0])
          Standard\assert(marks[0] = UnibreakNative\GRAPHEMEBREAK_NOBREAK() && marks[1] = UnibreakNative\GRAPHEMEBREAK_INSIDEACHAR())
          Standard\assert(marks[2] = UnibreakNative\GRAPHEMEBREAK_BREAK() && marks[3] = UnibreakNative\GRAPHEMEBREAK_BREAK())
          Standard\puts("4 UTF-8 bytes: 2 grapheme clusters")
          return: 0
  ```

  Boundaries occur after the accent and after b; the accent’s first byte is marked as inside a character. The result has two clusters without separating a letter from its accent.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.lm3&lang=en&ref=main#line-1)

- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L11034)

  Gets the next Unicode character in a UTF-16 sequence. The index will be advanced to the next complete character, unless the end of string is reached in the middle of a UTF-16 surrogate pair.

  **Result:** the Unicode character beginning at the index; or
  #EOS if end of input is encountered

  **Call shape [`ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L11034):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
  ```

  **C implementation:** [unibreakdef.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-119)

  Source: [unibreakdef.c:108](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L108) · [unibreakdef.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_2853df539df9a409).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L11043)

  Gets the next Unicode character in a UTF-32 sequence. The index will be advanced to the next character.

  **Result:** the Unicode character beginning at the index; or
  #EOS if end of input is encountered

  **Call shape [`ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L11043):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
  ```

  **C implementation:** [unibreakdef.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-161)

  Source: [unibreakdef.c:151](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L151) · [unibreakdef.h:63](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_72611734c5fad56d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L11052)

  Function Prototype

  **Result:** the Unicode character beginning at the index; or
  #EOS if end of input is encountered

  **Call shape [`ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L11052):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gets the next Unicode character in a UTF-8 sequence.  The index will
  be advanced to the next complete character, unless the end of string
  is reached in the middle of a UTF-8 sequence.

  </details>

  **C implementation:** [unibreakdef.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-50)

  Source: [unibreakdef.c:39](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L39) · [unibreakdef.h:60](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_32e149b3ccd1c48f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)

<a id="example-capi_3cad491b1a01facf"></a>
### LMX example · `parserutils_charset_mibenum_from_name`

Resolve the name `UTF-8` to a numeric character set identifier. Pass the five bytes of the name.

```lm2
CharsetNumber:
    const_char_ptr: alias
    return: uint16_t
    run:
        size_t: length 5
        return: text\unicode\libparserutils\parserutils_charset_mibenum_from_name(alias length)
```

The character set registry assigns 106 to UTF-8. Programs can compare identifiers across spelling variants.

[`parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_3cad491b1a01facf) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L51) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L65)

**Practical examples**

- [Convert a UTF-8 code point](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#scenario-more_data_parserutils_utf8)

<a id="purpose-strings"></a>
## String operations

UTF-8 traversal moves by code points while retaining byte positions. iconv converts between encodings; stream buffers and vectors hold intermediate text-processing data.

### Encoding conversion

| Arguments | Meaning and use |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Input/output ranges and remaining byte counts. Iconv advances pointers and updates remaining lengths as it converts; cd retains state between chunks. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Target/source encoding names or a converter set; dst receives an encoded code point in the corresponding helpers. |

- [`text\unicode\UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11446)

  Convert a single Unicode codepoint to UTF-8.

  **Result:** the first byte past the newly-written UTF-8 sequence.

  **Call shape [`SDL_UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11446):**

  ```lm2
  text\unicode\sdl\UCS4ToUTF8(input_codepoint input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer pointed to by `dst` must be at least 4 bytes long, as this
  function may generate between 1 and 4 bytes of output.

  This function returns the first byte _after_ the newly-written UTF-8
  sequence, which is useful for encoding multiple codepoints in a loop, or
  knowing where to write a NULL-terminator character to end the string (in
  either case, plan to have a buffer of _more_ than 4 bytes!).

  If `codepoint` is an invalid value (outside the Unicode range, or a UTF-16
  surrogate value, etc), this will use U+FFFD (REPLACEMENT CHARACTER) for the
  codepoint instead, and not set an error.

  If `dst` is NULL, this returns NULL immediately without writing to the
  pointer and without setting an error.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-47)

  Source: [SDL_stdinc.h:4063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4063) · [SDL_stdinc.h:4090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_172dc0a169832184).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UCS4ToUTF8](https://wiki.libsdl.org/SDL3/SDL_UCS4ToUTF8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv`](../../docs/core_catalog/bindings/text.lm2#L11432)

  This function converts text between encodings, reading from and writing to a buffer.

  **Result:** the number of conversions on success, or a negative error code.

  **Call shape [`SDL_iconv`](../../docs/core_catalog/bindings/text.lm2#L11432):**

  ```lm2
  text\unicode\sdl\iconv(input_cd input_inbuf input_inbytesleft input_outbuf input_outbytesleft)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns the number of successful conversions on success. On error,
  SDL_ICONV_E2BIG is returned when the output buffer is too small, or
  SDL_ICONV_EILSEQ is returned when an invalid input sequence is encountered,
  or SDL_ICONV_EINVAL is returned when an incomplete input sequence is
  encountered.

  On exit:

  - inbuf will point to the beginning of the next multibyte sequence. On
  error, this is the location of the problematic input sequence. On
  success, this is the end of the input sequence.
  - inbytesleft will be set to the number of bytes left to convert, which
  will be 0 on success.
  - outbuf will point to the location where to store the next output byte.
  - outbytesleft will be set to the number of bytes left in the output
  buffer.

  threadsafety: Do not use the same SDL_iconv_t from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_iconv_open
  sa: SDL_iconv_close
  sa: SDL_iconv_string

  </details>

  **C implementation — source variants:** [SDL_iconv.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-48) · [SDL_iconv.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-234)

  Source: [SDL_stdinc.h:5853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5853) · [SDL_stdinc.h:5891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9511f82395c650da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_iconv](https://wiki.libsdl.org/SDL3/SDL_iconv) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11318)

  This function frees a context used for character set conversion.

  **Result:** 0 on success, or -1 on failure.

  **Call shape [`SDL_iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11318):**

  ```lm2
  text\unicode\sdl\iconv_close(input_cd)
  ```

  <a id="worked-capi_994f5ea02e503ed1"></a>
  **LMX example · `SDL_iconv_close`**

  Check whether `iconv_close` succeeded.

  ```lm2
  int: status text\unicode\sdl\iconv_close(cd)
  int: succeeded status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_iconv
  sa: SDL_iconv_open
  sa: SDL_iconv_string

  </details>

  **C implementation — source variants:** [SDL_iconv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-40) · [SDL_iconv.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-779)

  Source: [SDL_stdinc.h:5837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5837) · [SDL_stdinc.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5851)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_994f5ea02e503ed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_iconv_close](https://wiki.libsdl.org/SDL3/SDL_iconv_close) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11353)

  This function allocates a context for the specified character set conversion.

  **Result:** a handle that must be freed with SDL_iconv_close, or
  SDL_ICONV_ERROR on failure.

  **Call shape [`SDL_iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11353):**

  ```lm2
  text\unicode\sdl\iconv_open(input_tocode input_fromcode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_iconv
  sa: SDL_iconv_close
  sa: SDL_iconv_string

  </details>

  **C implementation — source variants:** [SDL_iconv.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-35) · [SDL_iconv.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-195)

  Source: [SDL_stdinc.h:5817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5817) · [SDL_stdinc.h:5834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af0ca4df868b57ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_iconv_open](https://wiki.libsdl.org/SDL3/SDL_iconv_open) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11464)

  Helper function to convert a string's encoding in one call.

  **Result:** a new string, converted to the new encoding, or NULL on error.

  **Call shape [`SDL_iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11464):**

  ```lm2
  text\unicode\sdl\iconv_string(input_tocode input_fromcode input_inbuf input_inbytesleft)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function converts a buffer or string between encodings in one pass.

  The string does not need to be NULL-terminated; this function operates on
  the number of bytes specified in `inbytesleft` whether there is a NULL
  character anywhere in the buffer.

  The returned string is owned by the caller, and should be passed to
  SDL_free when no longer needed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_iconv_open
  sa: SDL_iconv_close
  sa: SDL_iconv

  </details>

  **C implementation:** [SDL_iconv.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=en#line-790)

  Source: [SDL_stdinc.h:5901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5901) · [SDL_stdinc.h:5928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c30d16424e8c326c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_iconv_string](https://wiki.libsdl.org/SDL3/SDL_iconv_string) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9709)

  Convert a buffer of text from one codepage to another.

  **Call shape [`apr_xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9709):**

  ```lm2
  text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns APR_ENOTIMPL if charset transcoding is not available
  in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).
  Returns APR_INCOMPLETE if the input buffer ends in an incomplete
  multi-byte character.

  To correctly terminate the output buffer for some multi-byte
  character set encodings, a final call must be made to this function
  after the complete input string has been converted, passing
  the inbuf and inbytes_left parameters as NULL.  (Note that this
  mode only works from version 1.1.0 onwards)

  </details>

  **C implementation — source variants:** [xlate.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-283) · [xlate.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-446)

  Source: [apr_xlate.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L95) · [apr_xlate.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_da7b3914d672e787).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9735)

  Convert a single-byte character from one charset to another.

  **Call shape [`apr_xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9735):**

  ```lm2
  text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This only works when converting between single-byte character sets.
  -1 will be returned if the conversion can't be performed.

  </details>

  **C implementation — source variants:** [xlate.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-409) · [xlate.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-440)

  Source: [apr_xlate.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L138) · [apr_xlate.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b72ba506e5089df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### UTF-8 traversal and lengths

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `dst` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `lang`, `brks`, `maxlen` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Current string pointer/remainder, starting position or destination capacity. Names containing bytes explicitly count bytes; wstr supplies a wide string. |

- [`text\unicode\StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11478)

  Decode a UTF-8 string in reverse, one Unicode codepoint at a time.

  **Result:** the previous Unicode codepoint in the string.

  **Call shape [`SDL_StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11478):**

  ```lm2
  text\unicode\sdl\StepBackUTF8(input_start input_pstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will go to the start of the previous Unicode codepoint in the string,
  move `*pstr` to that location and return that codepoint.

  If `*pstr` is already at the start of the string), it will not advance
  `*pstr` at all.

  Generally this function is called in a loop until it returns zero,
  adjusting its parameter each iteration.

  If an invalid UTF-8 sequence is encountered, this function returns
  SDL_INVALID_UNICODE_CODEPOINT.

  Several things can generate invalid UTF-8 sequences, including overlong
  encodings, the use of UTF-16 surrogate values, and truncated data. Please
  refer to
  [RFC3629](https://www.ietf.org/rfc/rfc3629.txt)
  for details.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-270)

  Source: [SDL_stdinc.h:4032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4032) · [SDL_stdinc.h:4061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8dce1d7a320a0bbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StepBackUTF8](https://wiki.libsdl.org/SDL3/SDL_StepBackUTF8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11492)

  Decode a UTF-8 string, one Unicode codepoint at a time.

  **Result:** the first Unicode codepoint in the string.

  **Call shape [`SDL_StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11492):**

  ```lm2
  text\unicode\sdl\StepUTF8(input_pstr input_pslen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will return the first Unicode codepoint in the UTF-8 encoded string in
  `*pstr`, and then advance `*pstr` past any consumed bytes before returning.

  It will not access more than `*pslen` bytes from the string. `*pslen` will
  be adjusted, as well, subtracting the number of bytes consumed.

  `pslen` is allowed to be NULL, in which case the string _must_ be
  NULL-terminated, as the function will blindly read until it sees the NULL
  char.

  if `*pslen` is zero, it assumes the end of string is reached and returns a
  zero codepoint regardless of the contents of the string buffer.

  If the resulting codepoint is zero (a NULL terminator), or `*pslen` is
  zero, it will not advance `*pstr` or `*pslen` at all.

  Generally this function is called in a loop until it returns zero,
  adjusting its parameters each iteration.

  If an invalid UTF-8 sequence is encountered, this function returns
  SDL_INVALID_UNICODE_CODEPOINT and advances the string/length by one byte
  (which is to say, a multibyte sequence might produce several
  SDL_INVALID_UNICODE_CODEPOINT returns before it syncs to the next valid
  UTF-8 sequence).

  Several things can generate invalid UTF-8 sequences, including overlong
  encodings, the use of UTF-16 surrogate values, and truncated data. Please
  refer to
  [RFC3629](https://www.ietf.org/rfc/rfc3629.txt)
  for details.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-259)

  Source: [SDL_stdinc.h:3987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3987) · [SDL_stdinc.h:4030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6c7268f3de5929d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StepUTF8](https://wiki.libsdl.org/SDL3/SDL_StepUTF8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f71fbcd8b02164bf)

  Copy an UTF-8 string.

  **Result:** the number of bytes written, excluding the null terminator.

  **Call form `SDL_utf8strlcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function copies up to `dst_bytes` - 1 bytes from `src` to `dst` while
  also ensuring that the string written to `dst` does not end in a truncated
  multi-byte sequence. Finally, it appends a null terminator.

  `src` and `dst` must not overlap.

  Note that unlike SDL_strlcpy(), this function returns the number of bytes
  written, not the length of `src`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strlcpy

  </details>

  **C implementation:** [SDL_string.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-941)

  Source: [SDL_stdinc.h:3092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3092) · [SDL_stdinc.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f71fbcd8b02164bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_utf8strlcpy](https://wiki.libsdl.org/SDL3/SDL_utf8strlcpy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11340)

  Count the number of codepoints in a UTF-8 string.

  **Result:** The length (in codepoints, excluding the null terminator) of
  `src`.

  **Call shape [`SDL_utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11340):**

  ```lm2
  text\unicode\sdl\utf8strlen(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Counts the _codepoints_, not _bytes_, in `str`, excluding the null
  terminator.

  If you need to count the bytes in a string instead, consider using
  SDL_strlen().

  Since this handles Unicode, it expects the strings to be well-formed UTF-8
  and not a null-terminated string of arbitrary bytes. Bytes that are not
  valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), so a malformed or incomplete UTF-8 sequence might increase the
  count by several replacement characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_utf8strnlen
  sa: SDL_strlen

  </details>

  **C implementation:** [SDL_string.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-976)

  Source: [SDL_stdinc.h:3393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3393) · [SDL_stdinc.h:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6833a187aa35088).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_utf8strlen](https://wiki.libsdl.org/SDL3/SDL_utf8strlen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11506)

  Count the number of codepoints in a UTF-8 string, up to n bytes.

  **Result:** The length (in codepoints, excluding the null terminator) of `src`
  but never more than `maxlen`.

  **Call shape [`SDL_utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11506):**

  ```lm2
  text\unicode\sdl\utf8strnlen(input_str input_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Counts the _codepoints_, not _bytes_, in `str`, excluding the null
  terminator.

  If you need to count the bytes in a string instead, consider using
  SDL_strnlen().

  The counting stops at `bytes` bytes (not codepoints!). This seems
  counterintuitive, but makes it easy to express the total size of the
  string's buffer.

  Since this handles Unicode, it expects the strings to be well-formed UTF-8
  and not a null-terminated string of arbitrary bytes. Bytes that are not
  valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), so a malformed or incomplete UTF-8 sequence might increase the
  count by several replacement characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_utf8strlen
  sa: SDL_strnlen

  </details>

  **C implementation:** [SDL_string.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-985)

  Source: [SDL_stdinc.h:3421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3421) · [SDL_stdinc.h:3452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3452)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04c99759c8a1ec7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_utf8strnlen](https://wiki.libsdl.org/SDL3/SDL_utf8strnlen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslen`](../../docs/core_catalog/bindings/text.lm2#L11412)

  This works exactly like wcslen() but doesn't require access to a C runtime.

  **Result:** the length (in wchar_t values, excluding the null terminator) of
  `wstr`.

  **Call shape [`SDL_wcslen`](../../docs/core_catalog/bindings/text.lm2#L11412):**

  ```lm2
  text\unicode\sdl\wcslen(input_wstr)
  ```

  <a id="worked-capi_f96eeef53aa2484b"></a>
  **LMX example · `SDL_wcslen`**

  Compare the result of `wcslen` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured text\unicode\sdl\wcslen(wstr)
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Counts the number of wchar_t values in `wstr`, excluding the null
  terminator.

  Like SDL_strlen only counts bytes and not codepoints in a UTF-8 string,
  this counts wchar_t values in a string, even if the string's encoding is of
  variable width, like UTF-16.

  Also be aware that wchar_t is different sizes on different platforms (4
  bytes on Linux, 2 on Windows, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_wcsnlen
  sa: SDL_utf8strlen
  sa: SDL_utf8strnlen

  </details>

  **C implementation:** [SDL_string.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-750)

  Source: [SDL_stdinc.h:2693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2693) · [SDL_stdinc.h:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f96eeef53aa2484b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcslen](https://wiki.libsdl.org/SDL3/SDL_wcslen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11580)

  This works exactly like wcsnlen() but doesn't require access to a C runtime.

  **Result:** the length (in wide characters, excluding the null terminator) of
  `wstr` but never more than `maxlen`.

  **Call shape [`SDL_wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11580):**

  ```lm2
  text\unicode\sdl\wcsnlen(input_wstr input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Counts up to a maximum of `maxlen` wchar_t values in `wstr`, excluding the
  null terminator.

  Like SDL_strnlen only counts bytes and not codepoints in a UTF-8 string,
  this counts wchar_t values in a string, even if the string's encoding is of
  variable width, like UTF-16.

  Also be aware that wchar_t is different sizes on different platforms (4
  bytes on Linux, 2 on Windows, etc).

  Also, `maxlen` is a count of wide characters, not bytes!

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_wcslen
  sa: SDL_utf8strlen
  sa: SDL_utf8strnlen

  </details>

  **C implementation:** [SDL_string.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-763)

  Source: [SDL_stdinc.h:2720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2720) · [SDL_stdinc.h:2749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91eb041f35d1f136).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsnlen](https://wiki.libsdl.org/SDL3/SDL_wcsnlen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9986)

  **Call shape [`gb_utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9986):**

  ```lm2
  text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
  ```

  **Implementation in header:** [gb.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6958)

  Source: [gb.h:1414](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b6b84074b4d9a383).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_codepoint_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

- [`text\unicode\utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L10023)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L10023):**

  ```lm2
  text\unicode\gb\utf8_strlen(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  UTF-8 Handling

  NOTE(bill): Does not check if utf-8 string is valid

  </details>

  **Implementation in header:** [gb.h:6115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6115)

  Source: [gb.h:1396](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1396) · [gb.h:1403](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_842915c2c0b900ee).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

- [`text\unicode\utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9975)

  **Call shape [`gb_utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9975):**

  ```lm2
  text\unicode\gb\utf8_strnlen(input_str input_max_len)
  ```

  **Implementation in header:** [gb.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6131)

  Source: [gb.h:1404](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9ca4fb80693dddb9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11192)

  Sets the line breaking information for a UTF-8 input string.

  **Call shape [`set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11192):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: #set_linebreaks for a note about `lang.`

  </details>

  **C implementation:** [linebreak.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1545)

  Source: [linebreak.c:1534](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1534) · [linebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_ca52386c878ed1f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11165)

  Sets the line breaking information for a UTF-8 input string.

  **Result:** The number of entries in brks filled. This is equal to
  the number of code-points in the source string.

  **Call shape [`set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11165):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: #set_linebreaks for a note about `lang.`

  </details>

  **C implementation:** [linebreak.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1568)

  Source: [linebreak.c:1555](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1555) · [linebreak.h:72](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_db82fc500e67e2c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf8_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11202)

  Sets the word breaking information for a UTF-8 input string.

  **Call shape [`set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11202):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [wordbreak.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-477)

  Source: [wordbreak.c:467](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L467) · [wordbreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_970608ec0995ecb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

### Stream buffers and vectors

| Arguments | Meaning and use |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | A stream buffer/vector and appended data/length. Item_size sets element size and chunk_size allocation growth; enc/csdetect controls encoding detection. |

- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10342)

  Append data to a memory buffer

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10342):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
  ```

  **C implementation:** [buffer.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-120)

  Source: [buffer.c:112](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L112) · [buffer.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_d21de8e81c08d6f6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)

- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_1e156a884096905a)

  **Call form `parserutils_buffer_appendv`:** variadic arguments require a finite typed specialization

  **C implementation:** [buffer.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-144)

  Source: [buffer.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33) · [buffer.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_1e156a884096905a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_appendv](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33)

- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10870)

  Create a memory buffer

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on bad parameters,
  PARSERUTILS_NOMEM on memory exhausion

  **Call shape [`parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10870):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
  ```

  **C implementation:** [buffer.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-23)

  Source: [buffer.c:15](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L15) · [buffer.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_a69a57eb940bae13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)

- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10766)

  Destroy a memory buffer

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10766):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
  ```

  **C implementation:** [buffer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-55)

  Source: [buffer.c:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L49) · [buffer.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_b619cbe29f2671f5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)

- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10376)

  Discard a section of a memory buffer

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10376):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
  ```

  **C implementation:** [buffer.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-208)

  Source: [buffer.c:200](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L200) · [buffer.h:37](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_10d0a5d1797e2861).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_discard](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)

- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10773)

  Extend the amount of space allocated for a memory buffer

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10773):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
  ```

  **C implementation:** [buffer.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-235)

  Source: [buffer.c:229](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L229) · [buffer.h:40](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_cb8a4a9f70641602).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_grow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)

- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10360)

  Insert data into a memory buffer

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10360):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
  ```

  **C implementation:** [buffer.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-175)

  Source: [buffer.c:166](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L166) · [buffer.h:35](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_acf24a41f17c67d9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)

- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10778)

  **Call shape [`parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10778):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
  ```

  **C implementation:** [buffer.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=en#line-249)

  Source: [buffer.h:42](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_93d408d1105e17fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_buffer_randomise](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10494)

  Advance the stream's current position

  **Call shape [`parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10494):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
  ```

  **Implementation in header:** [inputstream.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-151)

  Source: [inputstream.h:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L145) · [inputstream.h:151](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_2c34957c0bb6eecd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_advance](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)

- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10459)

  Append data to an input stream

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10459):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
  ```

  **C implementation:** [inputstream.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-169)

  Source: [inputstream.c:161](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L161) · [inputstream.h:56](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_7942889af8a252d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)

- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L10150)

  Create an input stream

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on bad parameters,
  PARSERUTILS_NOMEM on memory exhaustion,
  PARSERUTILS_BADENCODING on unsupported encoding

  The value 0 is defined as being the lowest priority encoding source
  (i.e. the default fallback encoding). Beyond this, no further
  interpretation is made upon the encoding source.

  **Call shape [`parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L10150):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
  ```

  **C implementation:** [inputstream.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-59)

  Source: [inputstream.c:43](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L43) · [inputstream.h:48](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_4df13508fa7c1813).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)

- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10809)

  Destroy an input stream

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10809):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
  ```

  **C implementation:** [inputstream.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-144)

  Source: [inputstream.c:138](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L138) · [inputstream.h:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_9cf443765e870cef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)

- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10468)

  Insert data into stream at current location

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10468):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
  ```

  **C implementation:** [inputstream.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-195)

  Source: [inputstream.c:187](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L187) · [inputstream.h:60](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_935aadb691a208c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)

- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10517)

  Look at the character in the stream that starts at offset bytes from the cursor

  **Result:** PARSERUTILS_OK on success,
  _NEEDDATA on reaching the end of available input,
  _EOF on reaching the end of all input,
  _BADENCODING if the input cannot be decoded,
  _NOMEM on memory exhaustion,
  _BADPARM if bad parameters are passed.

  Once the character pointed to by the result of this call has been advanced
  past (i.e. parserutils_inputstream_advance has caused the stream cursor to
  pass over the character), then no guarantee is made as to the validity of
  the data pointed to. Thus, any attempt to dereference the pointer after
  advancing past the data it points to is a bug.

  **Call shape [`parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10517):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
  ```

  **Implementation in header:** [inputstream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=en#line-91)

  Source: [inputstream.h:70](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L70) · [inputstream.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_4a25dca357aa3913).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)

- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10532)

  Slow form of css_inputstream_peek.

  **Result:** PARSERUTILS_OK on success,
  _NEEDDATA on reaching the end of available input,
  _EOF on reaching the end of all input,
  _BADENCODING if the input cannot be decoded,
  _NOMEM on memory exhaustion,
  _BADPARM if bad parameters are passed.

  Once the character pointed to by the result of this call has been advanced
  past (i.e. parserutils_inputstream_advance has caused the stream cursor to
  pass over the character), then no guarantee is made as to the validity of
  the data pointed to. Thus, any attempt to dereference the pointer after
  advancing past the data it points to is a bug.

  **Call shape [`parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10532):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Look at the character in the stream that starts at
  offset bytes from the cursor (slow version)

  </details>

  **C implementation:** [inputstream.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=en#line-232)

  Source: [inputstream.c:211](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L211) · [inputstream.h:65](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_b79a2aa160f8aa4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_inputstream_peek_slow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)

- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10574)

  Append an item to the vector

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10574):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
  ```

  **C implementation:** [vector.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-87)

  Source: [vector.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L80) · [vector.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_711ead8bf76592cd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)

- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10844)

  Clear a vector

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10844):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_clear(input_vector)
  ```

  **C implementation:** [vector.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-136)

  Source: [vector.c:130](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L130) · [vector.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_184c390952db5836).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_clear](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)

- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10620)

  Create a vector

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on bad parameters,
  PARSERUTILS_NOMEM on memory exhaustion

  **Call shape [`parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10620):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
  ```

  **C implementation:** [vector.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-35)

  Source: [vector.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L25) · [vector.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_08a182e582fef122).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)

- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10851)

  Destroy a vector instance

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10851):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
  ```

  **C implementation:** [vector.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-69)

  Source: [vector.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L63) · [vector.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_74e0c63baae83f74).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)

- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10588)

  Acquire the length (in items) of the vector.

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10588):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
  ```

  <a id="worked-capi_8c0aae38811a975b"></a>
  **LMX example · `parserutils_vector_get_length`**

  Collect the inputs of `parserutils_vector_get_length` in one method description.

  ```lm2
  ReadParserutilsVectorGetLength:
      @text\unicode\libparserutils\parserutils_vector: vector
      @size_t: length
      return: text\unicode\libparserutils\parserutils_error
      run:
          return: text\unicode\libparserutils\parserutils_vector_get_length(vector length)
  ```

  Calling `run` yields a `parserutils_error` value that another method of the same input type can receive.

  **C implementation:** [vector.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-175)

  Source: [vector.c:168](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L168) · [vector.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_8c0aae38811a975b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_get_length](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)

- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10312)

  Peek at an item in a vector

  **Result:** Pointer to item, or NULL if no more

  **Call shape [`parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10312):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
  ```

  **C implementation:** [vector.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-223)

  Source: [vector.c:216](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L216) · [vector.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_ab370ec5422c0da5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)

- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10858)

  Remove the last item from a vector

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10858):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
  ```

  **C implementation:** [vector.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=en#line-155)

  Source: [vector.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L149) · [vector.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_185e653fa767d1be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils: parserutils_vector_remove_last](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)

### Wide strings and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Text, a code point or a codec context. Encoding/decoding converts between code points and bytes in the selected encoding. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Text length/language for boundary detection; brks receives break classes. Off/nextoff/prevoff supplies UTF-8 traversal positions; codepoint is one character. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | An element stack, wide strings for comparison/search or numeric parsing settings. Endp receives the number’s end; topage/frompage selects code pages. |

- [`text\unicode\wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11390)

  Compare two null-terminated wide strings.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11390):**

  ```lm2
  text\unicode\sdl\wcscmp(input_str1 input_str2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This only compares wchar_t values until it hits a null-terminating
  character; it does not care if the string is well-formed UTF-16 (or UTF-32,
  depending on your platform's wchar_t size), or uses valid Unicode values.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-840)

  Source: [SDL_stdinc.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2870) · [SDL_stdinc.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4a78867c528b5a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcscmp](https://wiki.libsdl.org/SDL3/SDL_wcscmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11401)

  Allocate a copy of a wide string.

  **Result:** a pointer to the newly-allocated wide string.

  **Call shape [`SDL_wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11401):**

  ```lm2
  text\unicode\sdl\wcsdup(input_wstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allocates enough space for a null-terminated copy of `wstr`, using
  SDL_malloc, and then makes a copy of the string into this space.

  The returned string is owned by the caller, and should be passed to
  SDL_free when no longer needed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-805)

  Source: [SDL_stdinc.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2807) · [SDL_stdinc.h:2823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00adf299d92645d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsdup](https://wiki.libsdl.org/SDL3/SDL_wcsdup) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6bdd411022220bd)

  Concatenate wide strings.

  **Result:** the length (in wide characters, excluding the null terminator) of
  the string in `dst` plus the length of `src`.

  **Call form `SDL_wcslcat`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function appends up to `maxlen` - SDL_wcslen(dst) - 1 wide characters
  from `src` to the end of the wide string in `dst`, then appends a null
  terminator.

  `src` and `dst` must not overlap.

  If `maxlen` - SDL_wcslen(dst) - 1 is less than or equal to 0, then `dst` is
  unmodified.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_wcslcpy

  </details>

  **C implementation:** [SDL_string.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-791)

  Source: [SDL_stdinc.h:2778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2778) · [SDL_stdinc.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6bdd411022220bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcslcat](https://wiki.libsdl.org/SDL3/SDL_wcslcat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a93a0f7c9fda842)

  Copy a wide string.

  **Result:** the length (in wide characters, excluding the null terminator) of
  `src`.

  **Call form `SDL_wcslcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function copies `maxlen` - 1 wide characters from `src` to `dst`, then
  appends a null terminator.

  `src` and `dst` must not overlap.

  If `maxlen` is 0, no wide characters are copied and no null terminator is
  written.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_wcslcat

  </details>

  **C implementation:** [SDL_string.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-776)

  Source: [SDL_stdinc.h:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2751) · [SDL_stdinc.h:2776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a93a0f7c9fda842).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcslcpy](https://wiki.libsdl.org/SDL3/SDL_wcslcpy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11548)

  Compare two wide strings up to a number of wchar_t values.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11548):**

  ```lm2
  text\unicode\sdl\wcsncmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This only compares wchar_t values; it does not care if the string is
  well-formed UTF-16 (or UTF-32, depending on your platform's wchar_t size),
  or uses valid Unicode values.

  Note that while this function is intended to be used with UTF-16 (or
  UTF-32, depending on your platform's definition of wchar_t), it is
  comparing raw wchar_t values and not Unicode codepoints: `maxlen` specifies
  a wchar_t limit! If the limit lands in the middle of a multi-wchar UTF-16
  sequence, it will only compare a portion of the final character.

  `maxlen` specifies a maximum number of wchar_t to compare; if the strings
  match to this number of wide chars (or both have matched to a
  null-terminator character before this count), they will be considered
  equal.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-856)

  Source: [SDL_stdinc.h:2889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2889) · [SDL_stdinc.h:2918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147056fcd3402bff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsncmp](https://wiki.libsdl.org/SDL3/SDL_wcsncmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11522)

  Search a wide string, up to n wide chars, for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11522):**

  ```lm2
  text\unicode\sdl\wcsnstr(input_haystack input_needle input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search ends once it finds the requested substring, or a null terminator
  value to end the string, or `maxlen` wide character have been examined. It
  is possible to use this function on a wide string without a null
  terminator.

  Note that this looks for strings of _wide characters_, not _codepoints_, so
  it's legal to search for malformed and incomplete UTF-16 sequences.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-815)

  Source: [SDL_stdinc.h:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2845) · [SDL_stdinc.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2868)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97897331e4104cd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsnstr](https://wiki.libsdl.org/SDL3/SDL_wcsnstr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11367)

  Search a wide string for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11367):**

  ```lm2
  text\unicode\sdl\wcsstr(input_haystack input_needle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search ends once it finds the requested substring, or a null terminator
  byte to end the string.

  Note that this looks for strings of _wide characters_, not _codepoints_, so
  it's legal to search for malformed and incomplete UTF-16 sequences.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-831)

  Source: [SDL_stdinc.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2825) · [SDL_stdinc.h:2843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef21f7e5b5e7854a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcsstr](https://wiki.libsdl.org/SDL3/SDL_wcsstr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcstol`](../../docs/core_catalog/bindings/text.lm2#L11566)

  Parse a `long` from a wide string.

  **Result:** the parsed `long`, or 0 if no number could be parsed.

  **Call shape [`SDL_wcstol`](../../docs/core_catalog/bindings/text.lm2#L11566):**

  ```lm2
  text\unicode\sdl\wcstol(input_str input_endp input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `str` starts with whitespace, then those whitespace characters are
  skipped before attempting to parse the number.

  If the parsed number does not fit inside a `long`, the result is clamped to
  the minimum and maximum representable `long` values.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strtol

  </details>

  **C implementation:** [SDL_string.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-912)

  Source: [SDL_stdinc.h:2992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2992) · [SDL_stdinc.h:3017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3017)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbfe64c20694616d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_wcstol](https://wiki.libsdl.org/SDL3/SDL_wcstol) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9763)

  Close a codepage translation handle.

  **Call shape [`apr_xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9763):**

  ```lm2
  text\unicode\apr_util\xlate_close(input_convset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return APR_ENOTIMPL if charset transcoding is not available
  in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

  </details>

  **C implementation — source variants:** [xlate.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-420) · [xlate.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-455)

  Source: [apr_xlate.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L149) · [apr_xlate.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9754210f03d3130e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9752)

  Set up for converting text from one charset to another.

  **Call shape [`apr_xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9752):**

  ```lm2
  text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Specify APR_DEFAULT_CHARSET for one of the charset
  names to indicate the charset of the source code at
  compile time.  This is useful if there are literal
  strings in the source code which must be translated
  according to the charset of the source code.
  APR_DEFAULT_CHARSET is not useful if the source code
  of the caller was not encoded in the same charset as
  APR at compile time.

  Specify APR_LOCALE_CHARSET for one of the charset
  names to indicate the charset of the current locale.

  Return APR_EINVAL if unable to procure a convset, or APR_ENOTIMPL
  if charset transcoding is not available in this instance of
  apr-util at all (i.e., APR_HAS_XLATE is undefined).

  </details>

  **C implementation — source variants:** [xlate.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-198) · [xlate.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-427)

  Source: [apr_xlate.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L41) · [apr_xlate.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3adafe90012d66e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9722)

  Find out whether or not the specified conversion is single-byte-only.

  **Call shape [`apr_xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9722):**

  ```lm2
  text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return APR_ENOTIMPL if charset transcoding is not available
  in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

  </details>

  **C implementation — source variants:** [xlate.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-277) · [xlate.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-435)

  Source: [apr_xlate.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L84) · [apr_xlate.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_26558b64b2b7c8b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L11251)

  Does nothing. This is kept for binary compatibility.

  **Call shape [`init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L11251):**

  ```lm2
  text\unicode\libunibreak\init_linebreak()
  ```

  **C implementation:** [linebreak.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-548)

  Source: [linebreak.c:545](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L545) · [linebreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_d24606064a58768e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: init_linebreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

- [`text\unicode\init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L11257)

  Initializes the wordbreak internals. It currently does nothing, but it may in the future.

  **Call shape [`init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L11257):**

  ```lm2
  text\unicode\libunibreak\init_wordbreak()
  ```

  **C implementation:** [wordbreak.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-63)

  Source: [wordbreak.c:59](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L59) · [wordbreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_4de5968266451706).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: init_wordbreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

- [`text\unicode\is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L11236)

  Tells whether a line break can occur between two Unicode characters. This is a wrapper function to expose a simple interface. Generally speaking, it is better to use #set_linebreaks_utf32 instead, since complicated cases involving combining marks, spaces, etc. cannot be correctly processed.

  **Result:** one of #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
  #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR

  **Call shape [`is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L11236):**

  ```lm2
  text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
  ```

  **C implementation:** [linebreak.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1656)

  Source: [linebreak.c:1643](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1643) · [linebreak.h:76](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_2478e5bc67112c89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: is_line_breakable](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9840)

  **Call shape [`lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9840):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
  ```

  <a id="worked-capi_6eeefe0602ba068d"></a>
  **LMX example · `lmx_ea_iswalnum`**

  Test whether the digit “7” is allowed in a field limited to letters and digits. Its code point is 55.

  ```lm2
  text\unicode\ea_libc\lmx_ea_wint_t: point 55
  int: classification text\unicode\ea_libc\lmx_ea_iswalnum(point)
  int: allowed classification != 0
  ```

  The classification is nonzero for “7”, making `allowed` equal to 1. The classification itself need not equal 1.

  **C implementation:** [iswalnum.c:3 (iswalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6eeefe0602ba068d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9850)

  **Call shape [`lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9850):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
  ```

  **C implementation:** [iswblank.c:4 (iswblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=en#line-4)

  Source: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6962c9adda983a8a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9855)

  **Call shape [`lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9855):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
  ```

  **C implementation:** [iswcntrl.c:3 (iswcntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c4d278fdc6084fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9865)

  **Call shape [`lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9865):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
  ```

  **C implementation:** [iswgraph.c:3 (iswgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_2807173db2507c60).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9875)

  **Call shape [`lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9875):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
  ```

  **C implementation:** [iswprint.c:10 (iswprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=en#line-10)

  Source: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_1829053fbb0edc07).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9880)

  **Call shape [`lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9880):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
  ```

  **C implementation:** [iswpunct.c:7 (iswpunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_324696f2076e537b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L10129)

  Convert a string to a parserutils error value

  **Result:** Error code, or PARSERUTILS_OK if unknown

  **Call shape [`parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L10129):**

  ```lm2
  text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a string representation of an error name to a parserutils error code

  </details>

  **C implementation:** [errors.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-59)

  Source: [errors.c:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L52) · [errors.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_99e3cf4a3252993f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10724)

  Convert a parserutils error value to a string

  **Result:** Pointer to string representation of error, or NULL if unknown.

  **Call shape [`parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10724):**

  ```lm2
  text\unicode\libparserutils\parserutils_error_to_string(input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a parserutils error code to a string

  </details>

  **C implementation:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

  Source: [errors.c:12](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L12) · [errors.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_63e55d793af8587b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10604)

  Create a stack

  **Result:** PARSERUTILS_OK on success,
  PARSERUTILS_BADPARM on bad parameters
  PARSERUTILS_NOMEM on memory exhaustion

  **Call shape [`parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10604):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
  ```

  **C implementation:** [stack.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-35)

  Source: [stack.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L25) · [stack.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_9ff3080f9aa1aa5d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10821)

  Destroy a stack instance

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10821):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
  ```

  **C implementation:** [stack.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-69)

  Source: [stack.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L63) · [stack.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_ef8677069caf987b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10832)

  Retrieve a pointer to the current item on the stack

  **Result:** Pointer to item on stack, or NULL if none

  **Call shape [`parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10832):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
  ```

  **C implementation:** [stack.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-151)

  Source: [stack.c:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L145) · [stack.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_911edf4d67cb15ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10560)

  Pop an item off a stack

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise.

  **Call shape [`parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10560):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
  ```

  **C implementation:** [stack.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-126)

  Source: [stack.c:119](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L119) · [stack.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_62acb99751c38669).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10546)

  Push an item onto the stack

  **Result:** PARSERUTILS_OK on success, appropriate error otherwise

  **Call shape [`parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10546):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
  ```

  **C implementation:** [stack.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=en#line-87)

  Source: [stack.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L80) · [stack.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_8ab6e302a470f631).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11098)

  Sets the line breaking information for a UTF-16 input string.

  **Call shape [`set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11098):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: #set_linebreaks for a note about `lang.`

  </details>

  **C implementation:** [linebreak.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1589)

  Source: [linebreak.c:1578](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1578) · [linebreak.h:68](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_f06785d5966c5853).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11071)

  Sets the line breaking information for a UTF-16 input string.

  **Result:** The number of entries in brks filled. This is equal to
  the number of code-points in the source string.

  **Call shape [`set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11071):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: #set_linebreaks for a note about `lang.`

  </details>

  **C implementation:** [linebreak.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1612)

  Source: [linebreak.c:1599](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1599) · [linebreak.h:74](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_f8eac6bcfe9283d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf16_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11136)

  Sets the line breaking information for a UTF-32 input string.

  **Call shape [`set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11136):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: #set_linebreaks for a note about `lang.`

  </details>

  **C implementation:** [linebreak.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1633)

  Source: [linebreak.c:1622](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1622) · [linebreak.h:70](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_064a12979df5095d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11108)

  Sets the word breaking information for a UTF-16 input string.

  **Call shape [`set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11108):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [wordbreak.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-497)

  Source: [wordbreak.c:487](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L487) · [wordbreak.h:67](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_cb2d23e092c29375).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11146)

  Sets the word breaking information for a UTF-32 input string.

  **Call shape [`set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11146):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
  ```

  **C implementation:** [wordbreak.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-517)

  Source: [wordbreak.c:507](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L507) · [wordbreak.h:69](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_7f28fbd1caf64b93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

- [`text\unicode\ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L11218)

  **Call shape [`ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L11218):**

  ```lm2
  text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
  ```

  **Implementation in header:** [unibreakdef.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-65)

  Source: [unibreakdef.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_1e391efbb488d9ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_bsearch](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

<a id="example-capi_2478e5bc67112c89"></a>
#### LMX example · `is_line_breakable`

May a line break occur between a and b? Pass Unicode values 97 and 98 with a null language pointer for default rules.

```lm2
BetweenLetters:
    const_char_ptr: language
    return: int
    run:
        text\unicode\libunibreak\utf32_t: left 97
        text\unicode\libunibreak\utf32_t: right 98
        return: text\unicode\libunibreak\is_line_breakable(left right language)
```

Code 2 prohibits the break. Ordinary line layout keeps these letters together.

[`is_line_breakable`](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#method-capi_2478e5bc67112c89) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L72)

**Practical examples**

- [Find user-perceived character boundaries](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.md#scenario-more_data_unibreak_graphemes)
