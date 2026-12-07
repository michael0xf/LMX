# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8236) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1219) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L2955) | Memory, strings, containers, files and system services. |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L7035) | Shortest round-trip binary-floating-point conversion plus fixed/exponential formatting. |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8304) | Match a compact subset of regular expressions and report both the match position and length. |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3502) | Intern byte strings in a shared reference-counted table so equal strings can share identity. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L17) | Pool-allocated strings, escaping, splitting and formatting. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L7179) | Portable string functions, formatting and UTF-8 conversion. |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10179) | UTF-8 string helpers distinguish code points from the number of bytes needed to encode them. |

## Related groups

- [Fonts](text-font.en.md) — `text\font`.
- [Regular expressions](text-regex.en.md) — `text\regex`.
- [Text search](text-search.en.md) — `text\search`.
- [Unicode text](text-unicode.en.md) — `text\unicode`.

## Standard methods

### Text search and transformations

| Method | Form | Action |
| --- | --- | --- |
| [`text\compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L92) | `compare(first, second, order)` | Compare byte strings lexicographically and return -1, 0 or 1. Defaults: `order` — `0`. |
| [`text\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L283) | `format(value, base)` | Format an exact integer in a radix from 2 to 36. Defaults: `base` — `10`. |
| [`text\indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L47) | `indexOf(text, part, start, same)` | Find the first byte substring from the supplied position, or -1 if absent. Defaults: `start` — `0`, `same` — `0`. |
| [`text\lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L57) | `lastIndexOf(text, part, start, same)` | Find the last byte substring at or before the supplied position. Defaults: `start` — `length(text)`, `same` — `0`. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L203) | `padLeft(text, width, fill)` | Pad text on the left with repetitions of the fill value up to the specified width. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L209) | `padRight(text, width, fill)` | Pad text on the right with repetitions of the fill value up to the specified width. |
| [`text\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L313) | `parse(text, base)` | Parse the whole string as an exact signed integer in a radix from 2 to 36. Defaults: `base` — `10`. |
| [`text\removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L267) | `removePrefix(text, affix, same)` | Remove one matching literal prefix. Defaults: `same` — `0`. |
| [`text\removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L273) | `removeSuffix(text, affix, same)` | Remove one matching literal suffix. Defaults: `same` — `0`. |
| [`text\translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L219) | `translate(text, from, to, same)` | Replace bytes simultaneously using two equal-length alphabets. Defaults: `same` — `0`. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L155) | `trim(text, chars, predicate, same)` | Remove selected boundary characters from both ends of text. Defaults: `predicate` — `0`, `same` — `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L167) | `trimEnd(text, chars, predicate, same)` | Remove selected characters from the end of text. Defaults: `predicate` — `0`, `same` — `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L161) | `trimStart(text, chars, predicate, same)` | Remove selected characters from the beginning of text. Defaults: `predicate` — `0`, `same` — `0`. |

### Sequence and text profiles

| Method | Form | Action |
| --- | --- | --- |
| [`text\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L106) (text) | `cycle(items, count, rejectNegative)` | Repeat text a specified finite number of times. Defaults: `rejectNegative` — `0`. |
| [`text\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L97) (text) | `join(parts, separator)` | Join text parts with the supplied separator. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L86) (text) | `padLeft(text, width, fill)` | Pad text on the left to the specified width; the profile supplies a default space. `fill` defaults to one space. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L89) (text) | `padRight(text, width, fill)` | Pad text on the right to the specified width; the profile supplies a default space. `fill` defaults to one space. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L71) (text) | `trim(text, chars, predicate, same)` | Remove selected characters from both ends of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L77) (text) | `trimEnd(text, chars, predicate, same)` | Remove selected characters from the end of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L74) (text) | `trimStart(text, chars, predicate, same)` | Remove selected characters from the beginning of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

## Contents

- [String buffers and sizes](#purpose-storage)
- [Character classes and case](#purpose-classification)
- [Comparison and search](#purpose-comparison)
- [Copying, joining and editing](#purpose-editing)
- [Splitting and parsing](#purpose-tokenization)
- [Formatting and numeric conversion](#purpose-format)
- [Encodings and Unicode](#purpose-encoding)

<a id="purpose-storage"></a>
## String buffers and sizes

A string buffer has length and capacity; an owning string releases allocated memory. Interning shares one record for equal strings, while a borrowed view depends on its original buffer.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `needle`, `prefix`, `haystack`, `suffix` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `slen`, `capacity`, `num_bytes`, `size` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `a`, `p`, `guid`, `pszGUID`, `cbGUID`, `pchGUID`, `size`, `capacity` | An allocator/pool, string-result storage or a GUID with a capacity-bounded buffer. A callback receives user state pw when visiting interned strings. |

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L7411)

  Get an ASCII string representation for a given SDL_GUID.

  **Call shape [`SDL_GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L7411):**

  ```lm2
  text\sdl\GUIDToString(input_guid input_pszGUID input_cbGUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_guid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L23) · [SDL_guid.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64fb8c7491bb3890).

- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L7770)

  Report the user's preferred locale.

  **Result:** a NULL terminated array of locale pointers, or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L7770):**

  ```lm2
  text\sdl\GetPreferredLocales(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_locale.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L66) · [SDL_locale.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ce9f47b67ae0fb2).

- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L7210)

  Convert a GUID string into a SDL_GUID structure.

  **Result:** a SDL_GUID structure.

  **Call shape [`SDL_StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L7210):**

  ```lm2
  text\sdl\StringToGUID(input_pchGUID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_guid.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L68) · [SDL_guid.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9f475d96619e219).

- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L7294)

  This works exactly like strlen() but doesn't require access to a C runtime.

  **Result:** the length (in bytes, excluding the null terminator) of `src`.

  **Call shape [`SDL_strlen`](../../docs/core_catalog/bindings/text.lm2#L7294):**

  ```lm2
  text\sdl\strlen(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3019) · [SDL_stdinc.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e6e3e983070e685).

- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L7743)

  Convert a string to lowercase.

  **Result:** the `str` pointer passed into this function.

  **Call shape [`SDL_strlwr`](../../docs/core_catalog/bindings/text.lm2#L7743):**

  ```lm2
  text\sdl\strlwr(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3233) · [SDL_stdinc.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ef971e09b8ea2b8).

- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L7618)

  This works exactly like strnlen() but doesn't require access to a C runtime.

  **Result:** the length (in bytes, excluding the null terminator) of `src` but
  never more than `maxlen`.

  **Call shape [`SDL_strnlen`](../../docs/core_catalog/bindings/text.lm2#L7618):**

  ```lm2
  text\sdl\strnlen(input_str input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3039) · [SDL_stdinc.h:3061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ba9a6cc0aff561f).

- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L7459)

  Search a string, up to n bytes, for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strnstr`](../../docs/core_catalog/bindings/text.lm2#L7459):**

  ```lm2
  text\sdl\strnstr(input_haystack input_needle input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3313) · [SDL_stdinc.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3334)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87cd76834fe8600b).

- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L7250)

  Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.

  **Result:** A pointer to the location, in str, of the first occurrence of a
  character present in the breakset, or NULL if none is found.

  **Call shape [`SDL_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L7250):**

  ```lm2
  text\sdl\strpbrk(input_str input_breakset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3954) · [SDL_stdinc.h:3970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3970)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8af9146a5dc659b5).

- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L7750)

  Reverse a string's contents.

  **Result:** `str`.

  **Call shape [`SDL_strrev`](../../docs/core_catalog/bindings/text.lm2#L7750):**

  ```lm2
  text\sdl\strrev(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3191) · [SDL_stdinc.h:3210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02806256cc84c5fc).

- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L7757)

  Convert a string to uppercase.

  **Result:** the `str` pointer passed into this function.

  **Call shape [`SDL_strupr`](../../docs/core_catalog/bindings/text.lm2#L7757):**

  ```lm2
  text\sdl\strupr(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3212) · [SDL_stdinc.h:3231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3231)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbb5fa5fe0f3a90b).

- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L316)

  Parse the C string `str` into an unsigned 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L316):**

  ```lm2
  text\apr\cstr_atoui(input_n input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_11cb29a87809e0b1).

- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L806)

  Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L806):**

  ```lm2
  text\apr\cstr_atoui64(input_n input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ccf274db4b6e1781).

- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L62)

  Return the number of line breaks in `msg`, allowing any kind of newline termination (CR, LF, CRLF, or LFCR), even inconsistent.

  **Call shape [`apr_cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L62):**

  ```lm2
  text\apr\cstr_count_newlines(input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ce193ffa5ddc0802).

- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L111)

  Skip the common prefix `prefix` from the C string `str`, and return a pointer to the next character after the prefix. Return `NULL` if `str` does not start with `prefix.`

  **Call shape [`apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L111):**

  ```lm2
  text\apr\cstr_skip_prefix(input_str input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_75435625dd422052).

- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L73)

  return the final element of the pathname

  **Result:** the final element of the path

  **Call shape [`apr_filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L73):**

  ```lm2
  text\apr\filepath_name_get(input_pathname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f37ebe768a936a24).

- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L474)

  create a string representation of an apr_off_t, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L474):**

  ```lm2
  text\apr\off_t_toa(input_p input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2ef87a3e55c4c66f).

- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L127)

  Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string. All negative sizes report ' - ', apr_strfsize only formats positive values.

  **Result:** The buf passed to apr_strfsize()

  **Call shape [`apr_strfsize`](../../docs/core_catalog/bindings/text.lm2#L127):**

  ```lm2
  text\apr\strfsize(input_size input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_179fb7f14ebef23d).

- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L2999)

  **Call shape [`gb_str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L2999):**

  ```lm2
  text\gb\str_has_prefix(input_str input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_57ec3afb230fcc1a).

- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3010)

  **Call shape [`gb_str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3010):**

  ```lm2
  text\gb\str_has_suffix(input_str input_suffix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8dba916a44c03beb).

- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3256)

  **Call shape [`gb_str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3256):**

  ```lm2
  text\gb\str_to_f32(input_str input_end_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e0a79d9ca70bd0e9).

- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3267)

  **Call shape [`gb_str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3267):**

  ```lm2
  text\gb\str_to_f64(input_str input_end_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_18c392bb3b23d5f9).

- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3281)

  **Call shape [`gb_str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3281):**

  ```lm2
  text\gb\str_to_i64(input_str input_end_ptr input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_09c2eeffd17a9b50).

- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3295)

  Make better

  **Call shape [`gb_str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3295):**

  ```lm2
  text\gb\str_to_u64(input_str input_end_ptr input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_33bbfba2dc5ca20f).

- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3050)

  **Call shape [`gb_string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3050):**

  ```lm2
  text\gb\string_capacity(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b8862383050ce3d6).

- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L2971)

  **Call shape [`gb_string_clear`](../../docs/core_catalog/bindings/text.lm2#L2971):**

  ```lm2
  text\gb\string_clear(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e81e03c7f682a3b1).

- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L2976)

  **Call shape [`gb_string_free`](../../docs/core_catalog/bindings/text.lm2#L2976):**

  ```lm2
  text\gb\string_free(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c8e3e369da87deb5).

- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L3055)

  **Call shape [`gb_string_length`](../../docs/core_catalog/bindings/text.lm2#L3055):**

  ```lm2
  text\gb\string_length(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cf1b3d794194c742).

- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L3079)

  **Call shape [`gb_string_make`](../../docs/core_catalog/bindings/text.lm2#L3079):**

  ```lm2
  text\gb\string_make(input_a input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_49cac947d39ce7ab).

- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3105)

  **Call shape [`gb_string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3105):**

  ```lm2
  text\gb\string_make_length(input_a input_str input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d98125c1d20d1e5a).

- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3067)

  **Call shape [`gb_string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3067):**

  ```lm2
  text\gb\string_make_reserve(input_a input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a43dbb961e55faa3).

- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L3141)

  **Call shape [`gb_string_set`](../../docs/core_catalog/bindings/text.lm2#L3141):**

  ```lm2
  text\gb\string_set(input_str input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d7619a4dec9efe60).

- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L3019)

  **Call shape [`gb_strlen`](../../docs/core_catalog/bindings/text.lm2#L3019):**

  ```lm2
  text\gb\strlen(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a6600473b2590246).

- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L3201)

  **Call shape [`gb_strnlen`](../../docs/core_catalog/bindings/text.lm2#L3201):**

  ```lm2
  text\gb\strnlen(input_str input_max_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ffb6610e92d49c9f).

- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L3407)

  **Call shape [`gb_strrev`](../../docs/core_catalog/bindings/text.lm2#L3407):**

  ```lm2
  text\gb\strrev(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ff9f806096e28d68).

- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1235)

  **Call shape [`lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1235):**

  ```lm2
  text\ea_libc\lmx_ea_strcoll(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b424c41a817776bd).

- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1297)

  **Call shape [`lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1297):**

  ```lm2
  text\ea_libc\lmx_ea_strlen(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_0dafa6ac0fc5efb1).

- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1472)

  **Call shape [`lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1472):**

  ```lm2
  text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b65c4b69b25773d0).

- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1409)

  **Call shape [`lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1409):**

  ```lm2
  text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b87fbb57672d5fc6).

- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1246)

  **Call shape [`lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1246):**

  ```lm2
  text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a052a2f5cfd18d9c).

- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3516)

  Intern a string.

  **Result:** Result of operation, if not OK then the value pointed
  to by `ret` will not be valid.

  **Call shape [`lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3516):**

  ```lm2
  text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_6ed903f5d6d05d4f).

- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3528)

  Iterate the context and return every string in it.

  **Call shape [`lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3528):**

  ```lm2
  text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_e1a5f51567a009c5).

- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3611)

  Destroy an unreffed lwc_string.

  **Call shape [`lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3611):**

  ```lm2
  text\libwapcaplet\lwc_string_destroy(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_5c3711198e4ab1eb).

- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3602)

  Increment the reference count on an lwc_string.

  **Result:** The string pointer to use in your new data structure.

  **Upstream example:**

  ```c
    myobject->str = lwc_string_ref(myparent->str);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3602):**

  ```lm2
  text\libwapcaplet\lwc_string_ref(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_2f48884dda930af0).

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Call template: `text\lwc_intern_string`

Intern the three ASCII bytes LMX and verify the stored byte length and content.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_netsurf_extra_libwapcaplet_readonly_char_891b802b3e: s
        size_t: slen
        @@c.lwc_string: ret
        return: c.lwc_error
        run:
            return: text\lwc_intern_string(s slen ret)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `s` | Three readable ASCII bytes L,M,X. |
| `slen` | `3` — Byte count; input need not include a terminal NUL. |
| `ret` | Writable native lwc_string pointer slot initialized to null; retain the returned reference until checks finish. |

Conditions of this example:

- Admit the lwc_error projection; check and release the returned reference with lwc_string_unref after use.
- The intern table is shared state; follow the retained library ownership/concurrency contract rather than copying raw string pointers.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read the stored string length through lwc_string_length or an admitted observer. | `3` |
| Compare the interned string data to exactly the three bytes LMX. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L62) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L89)

Test execution status: `NOT_RUN`.

<a id="purpose-classification"></a>
## Character classes and case

Predicates classify a character as a digit, letter, whitespace or punctuation. Byte and Unicode interfaces take different units; case conversion follows the selected family.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | A tested character or source/destination for case conversion; hash/ret receives the corresponding string-query result. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L7306)

  Query if a character is alphabetic (a letter) or a number.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isalnum`](../../docs/core_catalog/bindings/text.lm2#L7306):**

  ```lm2
  text\sdl\isalnum(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2198) · [SDL_stdinc.h:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9bfb391305fb3ac).

- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L7313)

  Query if a character is alphabetic (a letter).

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isalpha`](../../docs/core_catalog/bindings/text.lm2#L7313):**

  ```lm2
  text\sdl\isalpha(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2183) · [SDL_stdinc.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e645c52567fb6a75).

- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L7320)

  Report if a character is blank (a space or tab).

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isblank`](../../docs/core_catalog/bindings/text.lm2#L7320):**

  ```lm2
  text\sdl\isblank(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2213) · [SDL_stdinc.h:2226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aefc4708b2ead90a).

- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L7327)

  Report if a character is a control character.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L7327):**

  ```lm2
  text\sdl\iscntrl(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2228) · [SDL_stdinc.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3839f39892d142).

- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L7334)

  Report if a character is a numeric digit.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isdigit`](../../docs/core_catalog/bindings/text.lm2#L7334):**

  ```lm2
  text\sdl\isdigit(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2243) · [SDL_stdinc.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ec1769a1b6a84b).

- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L7341)

  Report if a character is any "printable" except space.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isgraph`](../../docs/core_catalog/bindings/text.lm2#L7341):**

  ```lm2
  text\sdl\isgraph(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2362) · [SDL_stdinc.h:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2381)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f69944795af7c45c).

- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L7348)

  Report if a character is lower case.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_islower`](../../docs/core_catalog/bindings/text.lm2#L7348):**

  ```lm2
  text\sdl\islower(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2328) · [SDL_stdinc.h:2341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2341)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dce6d7d93f491222).

- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L7355)

  Report if a character is "printable".

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isprint`](../../docs/core_catalog/bindings/text.lm2#L7355):**

  ```lm2
  text\sdl\isprint(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2343) · [SDL_stdinc.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fb2598ea2d618c2).

- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L7362)

  Report if a character is a punctuation mark.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_ispunct`](../../docs/core_catalog/bindings/text.lm2#L7362):**

  ```lm2
  text\sdl\ispunct(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2273) · [SDL_stdinc.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_949dbb37f55efcb8).

- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L7369)

  Report if a character is whitespace.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isspace`](../../docs/core_catalog/bindings/text.lm2#L7369):**

  ```lm2
  text\sdl\isspace(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2291) · [SDL_stdinc.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_139e67dc32d16993).

- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L7376)

  Report if a character is upper case.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isupper`](../../docs/core_catalog/bindings/text.lm2#L7376):**

  ```lm2
  text\sdl\isupper(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2313) · [SDL_stdinc.h:2326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b75543ca3c56666).

- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L7383)

  Report if a character is a hexadecimal digit.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L7383):**

  ```lm2
  text\sdl\isxdigit(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2258) · [SDL_stdinc.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0462f057799f0c6).

- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L7191)

  Search a UTF-8 string for the first instance of a specific substring, case-insensitively.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strcasestr`](../../docs/core_catalog/bindings/text.lm2#L7191):**

  ```lm2
  text\sdl\strcasestr(input_haystack input_needle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3336) · [SDL_stdinc.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3d2b4d83ffb1f3c).

- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L7390)

  Convert low-ASCII English letters to lowercase.

  **Result:** lowercase version of x, or x if no conversion available.

  **Call shape [`SDL_tolower`](../../docs/core_catalog/bindings/text.lm2#L7390):**

  ```lm2
  text\sdl\tolower(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2401) · [SDL_stdinc.h:2417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fac8fd49f6cb5dbe).

- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L7397)

  Convert low-ASCII English letters to uppercase.

  **Result:** capitalized version of x, or x if no conversion available.

  **Call shape [`SDL_toupper`](../../docs/core_catalog/bindings/text.lm2#L7397):**

  ```lm2
  text\sdl\toupper(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2383) · [SDL_stdinc.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46fb09b6926885c5).

- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L837)

  Remove all whitespace from a string

  **Result:** A pointer to the destination string's null terminator.

  **Call shape [`apr_collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L837):**

  ```lm2
  text\apr\collapse_spaces(input_dest input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac42ff0a28855383).

- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3416)

  ASCII only

  **Call shape [`gb_str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3416):**

  ```lm2
  text\gb\str_to_lower(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ae75548ca9d4ef6b).

- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3421)

  **Call shape [`gb_str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3421):**

  ```lm2
  text\gb\str_to_upper(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2aa812a11733b99e).

- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3045)

  **Call shape [`gb_string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3045):**

  ```lm2
  text\gb\string_available_space(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_78e6105312da72fc).

- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3129)

  **Call shape [`gb_string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3129):**

  ```lm2
  text\gb\string_make_space_for(input_str input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_13fffaa52c3e8748).

- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1307)

  **Call shape [`lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1307):**

  ```lm2
  text\ea_libc\lmx_ea_isalnum(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e5bc4b24504078cb).

- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1312)

  **Call shape [`lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1312):**

  ```lm2
  text\ea_libc\lmx_ea_isalpha(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3b4535afa504ce1c).

- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1317)

  **Call shape [`lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1317):**

  ```lm2
  text\ea_libc\lmx_ea_isascii(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_cd2e82028847f303).

- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1322)

  **Call shape [`lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1322):**

  ```lm2
  text\ea_libc\lmx_ea_isblank(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_387a25d37a5c0768).

- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1327)

  **Call shape [`lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1327):**

  ```lm2
  text\ea_libc\lmx_ea_iscntrl(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_68c5efc446c2355c).

- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1332)

  **Call shape [`lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1332):**

  ```lm2
  text\ea_libc\lmx_ea_isdigit(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_9a2aed75c5c48fc4).

- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1337)

  **Call shape [`lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1337):**

  ```lm2
  text\ea_libc\lmx_ea_isgraph(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_88d2a49b6601dc3d).

- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1342)

  **Call shape [`lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1342):**

  ```lm2
  text\ea_libc\lmx_ea_islower(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_dae5ed49158f2718).

- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1347)

  **Call shape [`lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1347):**

  ```lm2
  text\ea_libc\lmx_ea_isprint(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_444249b92f83877b).

- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1352)

  **Call shape [`lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1352):**

  ```lm2
  text\ea_libc\lmx_ea_ispunct(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4837bc69ae28d6db).

- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1357)

  **Call shape [`lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1357):**

  ```lm2
  text\ea_libc\lmx_ea_isspace(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_70b7e7aaec43040c).

- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1362)

  **Call shape [`lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1362):**

  ```lm2
  text\ea_libc\lmx_ea_isupper(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c06fee2119988cf1).

- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1367)

  **Call shape [`lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1367):**

  ```lm2
  text\ea_libc\lmx_ea_isxdigit(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a0ad1e46f99deb5a).

- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1372)

  **Call shape [`lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1372):**

  ```lm2
  text\ea_libc\lmx_ea_toascii(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_83bf3228014ee731).

- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1377)

  **Call shape [`lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1377):**

  ```lm2
  text\ea_libc\lmx_ea_tolower(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5ade8e04ec5676be).

- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1382)

  **Call shape [`lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1382):**

  ```lm2
  text\ea_libc\lmx_ea_toupper(input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_d2556c868cc855f7).

- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3542)

  Retrieve a hash value for the caseless content of the string.

  **Result:** Result of operation, if not ok then value pointed to by `ret` will
  not be valid.

  **Call shape [`lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3542):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_7995c4ac604c4f7b).

- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3572)

  Optain a lowercased lwc_string from given lwc_string.

  **Result:** Result of operation, if not OK then the value pointed
  to by `ret` will not be valid.

  **Call shape [`lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3572):**

  ```lm2
  text\libwapcaplet\lwc_string_tolower(input_str input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_f0ca87d2c53bdd5c).

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Strings to compare, a searched character or an accepted/rejected character set. Flags selects matching mode; matchlength receives the matched range length. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L7224)

  Compare two null-terminated UTF-8 strings, case-insensitively.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L7224):**

  ```lm2
  text\sdl\strcasecmp(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3886) · [SDL_stdinc.h:3912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c5412a4a933e780).

- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L7499)

  Search a string for the first instance of a specific byte.

  **Result:** a pointer to the first instance of `c` in the string, or NULL if
  not found.

  **Call shape [`SDL_strchr`](../../docs/core_catalog/bindings/text.lm2#L7499):**

  ```lm2
  text\sdl\strchr(input_str input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3254) · [SDL_stdinc.h:3272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae8d062bc7667be0).

- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L7233)

  Compare two null-terminated UTF-8 strings.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strcmp`](../../docs/core_catalog/bindings/text.lm2#L7233):**

  ```lm2
  text\sdl\strcmp(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3836) · [SDL_stdinc.h:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbd3656442acc778).

- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L7475)

  Compare two UTF-8 strings, case-insensitively, up to a number of bytes.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L7475):**

  ```lm2
  text\sdl\strncasecmp(input_str1 input_str2 input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3915) · [SDL_stdinc.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_562063819a1d6e7e).

- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L7485)

  Compare two UTF-8 strings up to a number of bytes.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strncmp`](../../docs/core_catalog/bindings/text.lm2#L7485):**

  ```lm2
  text\sdl\strncmp(input_str1 input_str2 input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3856) · [SDL_stdinc.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e444bc77700641b0).

- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L7507)

  Search a string for the last instance of a specific byte.

  **Result:** a pointer to the last instance of `c` in the string, or NULL if
  not found.

  **Call shape [`SDL_strrchr`](../../docs/core_catalog/bindings/text.lm2#L7507):**

  ```lm2
  text\sdl\strrchr(input_str input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3274) · [SDL_stdinc.h:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37898827164a8027).

- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L7199)

  Search a string for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strstr`](../../docs/core_catalog/bindings/text.lm2#L7199):**

  ```lm2
  text\sdl\strstr(input_haystack input_needle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3293) · [SDL_stdinc.h:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abe86cc98825c506).

- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L98)

  Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

  **Call shape [`apr_cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L98):**

  ```lm2
  text\apr\cstr_casecmp(input_str1 input_str2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_44941b95dfee448e).

- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L181)

  Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

  **Call shape [`apr_cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L181):**

  ```lm2
  text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_25c75f872f774a49).

- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L157)

  Return `TRUE` iff `str` matches any of the elements of `list`, a list of zero or more glob patterns.

  **Call shape [`apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L157):**

  ```lm2
  text\apr\cstr_match_glob_list(input_str input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62136220c38a4d21).

- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L164)

  Return `TRUE` iff `str` exactly matches any of the elements of `list.`

  **Call shape [`apr_cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L164):**

  ```lm2
  text\apr\cstr_match_list(input_str input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a7de0f68b5cca661).

- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L199)

  Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH. Note that there is no such thing as an illegal pattern.

  **Call shape [`apr_fnmatch`](../../docs/core_catalog/bindings/text.lm2#L199):**

  ```lm2
  text\apr\fnmatch(input_pattern input_strings input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c503ed2843a35086).

- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L84)

  Determine if the given pattern is a regular expression.

  **Result:** non-zero if pattern has any glob characters in it

  **Call shape [`apr_fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L84):**

  ```lm2
  text\apr\fnmatch_test(input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_02268407ea42fabc).

- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L252)

  Find all files that match a specified pattern in a directory. The returned array may be empty even if APR_SUCCESS was returned.

  **Result:** APR_SUCCESS if no processing errors occurred, APR error
  code otherwise

  **Call shape [`apr_match_glob`](../../docs/core_catalog/bindings/text.lm2#L252):**

  ```lm2
  text\apr\match_glob(input_dir_pattern input_result input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1b1e1cff6f6941f6).

- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L30)

  Do a natural order comparison of two strings ignoring the case of the strings.

  **Result:** Either <0, 0, or >0.  If the first string is less than the second
  this returns <0, if they are equivalent it returns 0, and if the
  first string is greater than second string it retuns >0.

  **Call shape [`apr_strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L30):**

  ```lm2
  text\apr\strnatcasecmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_632ed7047bb42203).

- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L39)

  Do a natural order comparison of two strings.

  **Result:** Either <0, 0, or >0.  If the first string is less than the second
  this returns <0, if they are equivalent it returns 0, and if the
  first string is greater than second string it retuns >0.

  **Call shape [`apr_strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L39):**

  ```lm2
  text\apr\strnatcmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4e856cdebc56894).

- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L2988)

  **Call shape [`gb_strcmp`](../../docs/core_catalog/bindings/text.lm2#L2988):**

  ```lm2
  text\gb\strcmp(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1d5586ee8f9f0df3).

- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3031)

  **Call shape [`gb_string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3031):**

  ```lm2
  text\gb\string_are_equal(input_lhs input_rhs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8697b21451608327).

- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L3215)

  **Call shape [`gb_strncmp`](../../docs/core_catalog/bindings/text.lm2#L3215):**

  ```lm2
  text\gb\strncmp(input_s1 input_s2 input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_608a47ff2673f4f5).

- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1421)

  **Call shape [`lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1421):**

  ```lm2
  text\ea_libc\lmx_ea_strchr(input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3a6fd19398f31ffe).

- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1427)

  **Call shape [`lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1427):**

  ```lm2
  text\ea_libc\lmx_ea_strchrnul(input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_0d5d07337858b7a6).

- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1229)

  **Call shape [`lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1229):**

  ```lm2
  text\ea_libc\lmx_ea_strcmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_f16b3223a7de23a8).

- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1279)

  **Call shape [`lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1279):**

  ```lm2
  text\ea_libc\lmx_ea_strcspn(input_s input_reject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4b4594aaf822e48b).

- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1396)

  **Call shape [`lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1396):**

  ```lm2
  text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_893acb003324ce93).

- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1433)

  **Call shape [`lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1433):**

  ```lm2
  text\ea_libc\lmx_ea_strrchr(input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_fe23867f572ba5f5).

- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1257)

  **Call shape [`lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1257):**

  ```lm2
  text\ea_libc\lmx_ea_strspn(input_s input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4727878fa1459595).

- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1268)

  **Call shape [`lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1268):**

  ```lm2
  text\ea_libc\lmx_ea_strstr(input_s input_needle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_aed8f20708db2b49).

- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3558)

  Check if two interned strings are case-insensitively equal.

  **Result:** Result of operation, if not ok then value pointed to by `ret` will
  not be valid.

  **Call shape [`lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3558):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_f546403665630b2b).

- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L8313)

  Compile regex string pattern to a regex_t-array.

  **Call shape [`re_compile`](../../docs/core_catalog/bindings/text.lm2#L8313):**

  ```lm2
  text\tiny_regex_c\re_compile(input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_857e86208a906625).

- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L8328)

  Find matches of the txt pattern inside text (will compile automatically first).

  **Call shape [`re_match`](../../docs/core_catalog/bindings/text.lm2#L8328):**

  ```lm2
  text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_25f09bf8f4ed9160).

- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L8343)

  Find matches of the compiled pattern inside text.

  **Call shape [`re_matchp`](../../docs/core_catalog/bindings/text.lm2#L8343):**

  ```lm2
  text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_c96d28a23380a292).

<a id="example-capi_25f09bf8f4ed9160"></a>
### Call template: `text\re_match`

Match a+ in caaab: the match begins at offset 1 and spans 3 bytes.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601: pattern
        c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601: text
        @int: matchlength
        return: int
        run:
            return: text\re_match(pattern text matchlength)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pattern` | NUL-terminated ASCII regular expression "a+". |
| `text` | NUL-terminated ASCII text "caaab". |
| `matchlength` | Writable native int initialized to a sentinel before the call. |

Conditions of this example:

- Serialize overlapping uses of this implementation or use separate isolated instances; re_compile uses static storage.

The check expects the native result: `1`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Observe the native int written through matchlength. | `3` |

[LMX example](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L59) · [LMX test](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L80)

Test execution status: `NOT_RUN`.

<a id="purpose-editing"></a>
## Copying, joining and editing

Copying and concatenation require sufficient destination capacity. Allocating functions return a new buffer; bounded variants report length or remaining space according to their contract.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Destination and copy/join sources with their lengths. Vec/nvec supplies parts; sep_chars and chop_whitespace controls splitting and trimming. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L7261)

  Allocate a copy of a string.

  **Result:** a pointer to the newly-allocated string.

  **Call shape [`SDL_strdup`](../../docs/core_catalog/bindings/text.lm2#L7261):**

  ```lm2
  text\sdl\strdup(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3148) · [SDL_stdinc.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61e0d5479bf73690).

- [`text\strlcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e)

  Concatenate strings.

  **Result:** the length (in characters, excluding the null terminator) of the
  string in `dst` plus the length of `src`.

  **Call form `SDL_strlcat`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_stdinc.h:3120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3120) · [SDL_stdinc.h:3146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3146)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e).

- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2)

  Copy a string.

  **Result:** the length (in characters, excluding the null terminator) of
  `src`.

  **Call form `SDL_strlcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_stdinc.h:3063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3063) · [SDL_stdinc.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2).

- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L7605)

  Allocate a copy of a string, up to n characters.

  **Result:** a pointer to the newly-allocated string.

  **Call shape [`SDL_strndup`](../../docs/core_catalog/bindings/text.lm2#L7605):**

  ```lm2
  text\sdl\strndup(input_str input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3166) · [SDL_stdinc.h:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4b97f2346d72da).

- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L1002)

  Copy up to dst_size characters from src to dst; does not copy past a NUL terminator in src, but always terminates dst with a NUL regardless.

  **Result:** Pointer to the NUL terminator of the destination string, dst

  **Call shape [`apr_cpystrn`](../../docs/core_catalog/bindings/text.lm2#L1002):**

  ```lm2
  text\apr\cpystrn(input_dst input_src input_dst_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_19c1783d5f276695).

- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L355)

  Like apr_cstr_split(), but append to existing `array` instead of creating a new one. Allocate the copied substrings in `pool` (i.e., caller decides whether or not to pass `array`->pool as `pool`).

  **Call shape [`apr_cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L355):**

  ```lm2
  text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fb196e7cfc44af2c).

- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L706)

  Duplicate a block of memory.

  **Result:** The new block of memory or NULL if m == NULL

  **Call shape [`apr_pmemdup`](../../docs/core_catalog/bindings/text.lm2#L706):**

  ```lm2
  text\apr\pmemdup(input_p input_m input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f54519932b76938a).

- [`text\pstrcat`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade)

  Concatenate multiple strings, allocating memory out a pool ... The strings to concatenate. The final string must be NULL

  **Result:** The new string

  **Call form `apr_pstrcat`:** variadic arguments require a finite typed specialization

  Source: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade).

- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L690)

  Concatenate multiple strings specified in a writev-style vector

  **Result:** The new string

  **Call shape [`apr_pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L690):**

  ```lm2
  text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5d4ac8c23534e143).

- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L533)

  duplicate a string into memory allocated out of a pool

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrdup`](../../docs/core_catalog/bindings/text.lm2#L533):**

  ```lm2
  text\apr\pstrdup(input_p input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_10bbc57a0873c1a0).

- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L551)

  Create a null-terminated string by making a copy of a sequence of characters and appending a null byte This is a faster alternative to apr_pstrndup(), for use when you know that the string being duplicated really has 'n' or more characters. If the string might contain fewer characters, use apr_pstrndup().

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L551):**

  ```lm2
  text\apr\pstrmemdup(input_p input_s input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70c18b1ef91f5938).

- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L562)

  Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated The amount of memory allocated from the pool is the length of the returned string including the NUL terminator

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrndup`](../../docs/core_catalog/bindings/text.lm2#L562):**

  ```lm2
  text\apr\pstrndup(input_p input_s input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3fc2951dc009fa86).

- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L3328)

  **Call shape [`gb_str_concat`](../../docs/core_catalog/bindings/text.lm2#L3328):**

  ```lm2
  text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_767bad30d6031f5e).

- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L3356)

  **Call shape [`gb_strcpy`](../../docs/core_catalog/bindings/text.lm2#L3356):**

  ```lm2
  text\gb\strcpy(input_dest input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a552847d2b016ece).

- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3040)

  **Call shape [`gb_string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3040):**

  ```lm2
  text\gb\string_allocation_size(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7ee94d32bf1689aa).

- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L3175)

  **Call shape [`gb_string_append`](../../docs/core_catalog/bindings/text.lm2#L3175):**

  ```lm2
  text\gb\string_append(input_str input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7e4aad9d53d1a70b).

- [`text\string_append_fmt`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720)

  **Call form `gb_string_append_fmt`:** variadic arguments require a finite typed specialization

  Source: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720).

- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3189)

  **Call shape [`gb_string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3189):**

  ```lm2
  text\gb\string_append_length(input_str input_other input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_606c6d997b2cd81f).

- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3163)

  **Call shape [`gb_string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3163):**

  ```lm2
  text\gb\string_appendc(input_str input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1a8916caeac40b05).

- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3091)

  **Call shape [`gb_string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3091):**

  ```lm2
  text\gb\string_duplicate(input_a input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f0ec5dc28dff3e1d).

- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L3152)

  **Call shape [`gb_string_trim`](../../docs/core_catalog/bindings/text.lm2#L3152):**

  ```lm2
  text\gb\string_trim(input_str input_cut_set)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_12c22550d462ce20).

- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L2963)

  **Call shape [`gb_string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L2963):**

  ```lm2
  text\gb\string_trim_space(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_40565e9e92a13e7c).

- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3383)

  **Call shape [`gb_strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3383):**

  ```lm2
  text\gb\strlcpy(input_dest input_source input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0d1429514e532727).

- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L3370)

  **Call shape [`gb_strncpy`](../../docs/core_catalog/bindings/text.lm2#L3370):**

  ```lm2
  text\gb\strncpy(input_dest input_source input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6a7064eff66fc27a).

- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1288)

  **Call shape [`lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1288):**

  ```lm2
  text\ea_libc\lmx_ea_strdup(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c096699a7ad0c90).

- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1483)

  **Call shape [`lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1483):**

  ```lm2
  text\ea_libc\lmx_ea_strndup(input_s input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_af70e9b7496fadeb).

- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3590)

  Intern a substring.

  **Result:** Result of operation, if not OK then the value
  pointed to by `ret` will not be valid.

  **Call shape [`lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3590):**

  ```lm2
  text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_6572edc5705ca087).

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `len`, `slen`, `srclen`, `bufsize` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Escaping/parsing output, characters and flags for the selected format. Sep sets the delimiter; token_context/cont retains the position between tokenization calls. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L216)

  Divide `input` into substrings, interpreting any char from `sep` as a token separator.

  **Call shape [`apr_cstr_split`](../../docs/core_catalog/bindings/text.lm2#L216):**

  ```lm2
  text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_da04f6f860128155).

- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L267)

  Get the next token from `*str` interpreting any char from `sep` as a token separator. Separators at the beginning of `str` will be skipped. Returns a pointer to the beginning of the first token in `*str` or NULL if no token is left. Modifies `str` such that the next call will return the next token.

  **Call shape [`apr_cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L267):**

  ```lm2
  text\apr\cstr_tokenize(input_sep input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a61220feb4e1dbd6).

- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L964)

  Escape control characters in a string, as performed by the shell's 'echo' command. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_echo`](../../docs/core_catalog/bindings/text.lm2#L964):**

  ```lm2
  text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c75ccc117ee11c48).

- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L984)

  Apply entity encoding to a string. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_entity`](../../docs/core_catalog/bindings/text.lm2#L984):**

  ```lm2
  text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f75cd60bbac14859).

- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1040)

  Convert binary data to a hex encoding.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

  **Call shape [`apr_escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1040):**

  ```lm2
  text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9feb97c3afad6cd3).

- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1060)

  Apply LDAP escaping to binary data. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

  **Call shape [`apr_escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1060):**

  ```lm2
  text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ce0dbe7f794cfc9d).

- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L943)

  Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808. In all cases if a ':' occurs before the first '/' in the URL, the URL should be prefixed with "./" (or the ':' escaped). In the case of Unix, this means leaving '/' alone, but otherwise doing what escape_path_segment() does. For efficiency reasons, we don't use escape_path_segment(), which is provided for reference. Again, RFC 1808 is where this stuff is defined.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or if the string was NULL

  **Call shape [`apr_escape_path`](../../docs/core_catalog/bindings/text.lm2#L943):**

  ```lm2
  text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1776000e12102593).

- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L880)

  Escape a path segment, as defined in RFC1808.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L880):**

  ```lm2
  text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_72e952d197f1cf64).

- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L890)

  Perform shell escaping on the provided string.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_shell`](../../docs/core_catalog/bindings/text.lm2#L890):**

  ```lm2
  text\apr\escape_shell(input_escaped input_str input_slen input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0460221c9d7632a6).

- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L900)

  Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or if the stirng was NULL

  **Call shape [`apr_escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L900):**

  ```lm2
  text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bab85f5ed6b14f12).

- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L403)

  Parse the options initialized by apr_getopt_init().

  **Result:** There are four potential status values on exit. They are:

  APR_EOF      --  No more options to parse
  APR_BADCH    --  Found a bad option character
  APR_BADARG   --  No argument followed the option flag
  APR_SUCCESS  --  The next option was found.

  **Call shape [`apr_getopt`](../../docs/core_catalog/bindings/text.lm2#L403):**

  ```lm2
  text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb3298ea05feb940).

- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1092)

  Initialize the arguments for parsing by apr_getopt(). Arguments 3 and 4 are most commonly argc and argv from main(argc, argv) The (*os)->errfn is initialized to fprintf(stderr... but may be overridden.

  **Call shape [`apr_getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1092):**

  ```lm2
  text\apr\getopt_init(input_os input_cont input_argc input_argv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d9d7b53a30c3592).

- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L382)

  Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".

  **Result:** There are four potential status values on exit.   They are:

  APR_EOF      --  No more options to parse
  APR_BADCH    --  Found a bad option character
  APR_BADARG   --  No argument followed the option flag
  APR_SUCCESS  --  The next option was found.

  When APR_SUCCESS is returned, os->ind gives the index of the first
  non-option argument.  On error, a message will be printed to stdout unless
  os->err is set to 0.  If os->interleave is set to nonzero, options can come
  after arguments, and os->argv will be permuted to leave non-option arguments
  at the end (the original argv is unaffected).

  **Call shape [`apr_getopt_long`](../../docs/core_catalog/bindings/text.lm2#L382):**

  ```lm2
  text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0c1366c721fc4af2).

- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L233)

  Display a prompt and read in the password from stdin. If the password entered must be truncated to fit in the provided buffer, APR_ENAMETOOLONG will be returned. Note that the bufsize paramater is passed by reference for no reason; its value will never be modified by the apr_password_get() function.

  **Call shape [`apr_password_get`](../../docs/core_catalog/bindings/text.lm2#L233):**

  ```lm2
  text\apr\password_get(input_prompt input_pwbuf input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08b2fd8c4cf62db8).

- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L613)

  Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L613):**

  ```lm2
  text\apr\pescape_echo(input_p input_str input_quote)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_439c88530ec57253).

- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L631)

  Apply entity encoding to a string, returning the result from a pool. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L631):**

  ```lm2
  text\apr\pescape_entity(input_p input_str input_toasc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef04623a076492de).

- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L743)

  Convert binary data to a hex encoding, and return the results from a pool.

  **Result:** A zero padded buffer allocated from the pool on success, or
  NULL if src was NULL.

  **Call shape [`apr_pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L743):**

  ```lm2
  text\apr\pescape_hex(input_p input_src input_slen input_colon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8026b71bc847ee57).

- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L725)

  Apply LDAP escaping to binary data, and return the results from a pool. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

  **Result:** A zero padded buffer allocated from the pool on success, or
  NULL if src was NULL.

  **Call shape [`apr_pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L725):**

  ```lm2
  text\apr\pescape_ldap(input_p input_src input_slen input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98649d336583e089).

- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L595)

  Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or if the string was NULL.

  **Call shape [`apr_pescape_path`](../../docs/core_catalog/bindings/text.lm2#L595):**

  ```lm2
  text\apr\pescape_path(input_p input_str input_partial)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67f6e595732efb9f).

- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L489)

  Escape a path segment, as defined in RFC1808, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L489):**

  ```lm2
  text\apr\pescape_path_segment(input_p input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5ec4c2fc29c4905b).

- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L498)

  Perform shell escaping on the provided string, returning the result from the pool.

  **Result:** the encoded string, allocated from the pool, or the original
  string if no escaping took place or the string was NULL.

  **Call shape [`apr_pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L498):**

  ```lm2
  text\apr\pescape_shell(input_p input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e3f5be933867d5a9).

- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L508)

  Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or if the string was NULL.

  **Call shape [`apr_pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L508):**

  ```lm2
  text\apr\pescape_urlencoded(input_p input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f4f6874bb5ca484).

- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L520)

  Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L520):**

  ```lm2
  text\apr\punescape_entity(input_p input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfd8f651bff7f9bf).

- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L672)

  Convert hex encoding to binary data, and return the results from a pool. If the colon character appears between pairs of hex digits, it will be ignored.

  **Result:** A buffer allocated from the pool on success, or NULL if src was
  NULL, or a bad character was present.

  **Call shape [`apr_punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L672):**

  ```lm2
  text\apr\punescape_hex(input_p input_str input_colon input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4b6935b0cc14a460).

- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L653)

  Unescapes a URL, leaving reserved characters intact, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are decoded, or NULL if a bad escape sequence is found
  or if a character on the forbid list is found, or if the original string
  was NULL.

  **Call shape [`apr_punescape_url`](../../docs/core_catalog/bindings/text.lm2#L653):**

  ```lm2
  text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8911c3512dc69be3).

- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L302)

  Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer

  **Call shape [`apr_tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L302):**

  ```lm2
  text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3ee8a3f6ef50feaa).

- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L920)

  Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L920):**

  ```lm2
  text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a15ab67580cd2856).

- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L336)

  Convert hex encoded string to binary data.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL, or APR_BADCH
  if a non hex character is present.

  **Call shape [`apr_unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L336):**

  ```lm2
  text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_322dab08ab10f540).

- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L862)

  Unescapes a URL, leaving reserved characters intact.

  **Result:** APR_SUCCESS on success, APR_NOTFOUND if no characters are
  decoded or the string is NULL, APR_EINVAL if a bad escape sequence is
  found, APR_BADCH if a character on the forbid list is found.

  **Call shape [`apr_unescape_url`](../../docs/core_catalog/bindings/text.lm2#L862):**

  ```lm2
  text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9a334432cc364e84).

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `text`, `src` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Numeric base, end-of-parse output and permitted bounds. Delim/saveptr/state services separate incremental tokenization operations. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L7272)

  Parse a `double` from a string.

  **Result:** the parsed `double`.

  **Call shape [`SDL_atof`](../../docs/core_catalog/bindings/text.lm2#L7272):**

  ```lm2
  text\sdl\atof(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3648) · [SDL_stdinc.h:3668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0777016e825c90a8).

- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L7283)

  Parse an `int` from a string.

  **Result:** the parsed `int`.

  **Call shape [`SDL_atoi`](../../docs/core_catalog/bindings/text.lm2#L7283):**

  ```lm2
  text\sdl\atoi(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3625) · [SDL_stdinc.h:3646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7407eab5e5593636).

- [`text\sscanf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f)

  This works exactly like sscanf() but doesn't require access to a C runtime.

  **Result:** the number of items that matched the format string.

  **Call form `SDL_sscanf`:** variadic arguments require a finite typed specialization

  Source: [SDL_stdinc.h:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4092) · [SDL_stdinc.h:4107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f).

- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L7522)

  Parse a `double` from a string.

  **Result:** the parsed `double`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtod`](../../docs/core_catalog/bindings/text.lm2#L7522):**

  ```lm2
  text\sdl\strtod(input_str input_endp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3807) · [SDL_stdinc.h:3834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afbb07ff70dd9296).

- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L7698)

  This works exactly like strtok_r() but doesn't require access to a C runtime.

  **Result:** A pointer to the next token, or NULL if no tokens remain.

  **Call shape [`SDL_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L7698):**

  ```lm2
  text\sdl\strtok_r(input_str input_delim input_saveptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3364) · [SDL_stdinc.h:3391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbc7a0273498042f).

- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L7591)

  Parse a `long` from a string.

  **Result:** the parsed `long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtol`](../../docs/core_catalog/bindings/text.lm2#L7591):**

  ```lm2
  text\sdl\strtol(input_str input_endp input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3670) · [SDL_stdinc.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a73dd07805b93c9).

- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L7540)

  Parse a `long long` from a string.

  **Result:** the parsed `long long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtoll`](../../docs/core_catalog/bindings/text.lm2#L7540):**

  ```lm2
  text\sdl\strtoll(input_str input_endp input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3739) · [SDL_stdinc.h:3770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c20edce08038cb6b).

- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L7557)

  Parse an `unsigned long` from a string.

  **Result:** the parsed `unsigned long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtoul`](../../docs/core_catalog/bindings/text.lm2#L7557):**

  ```lm2
  text\sdl\strtoul(input_str input_endp input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3704) · [SDL_stdinc.h:3735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3735)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_302ef9ea76893ffa).

- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L7574)

  Parse an `unsigned long long` from a string.

  **Result:** the parsed `unsigned long long`, or 0 if no number could be
  parsed.

  **Call shape [`SDL_strtoull`](../../docs/core_catalog/bindings/text.lm2#L7574):**

  ```lm2
  text\sdl\strtoull(input_str input_endp input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3772) · [SDL_stdinc.h:3804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bfa45d3c0e5a30c).

- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L7443)

  This works exactly like vsscanf() but doesn't require access to a C runtime.

  **Result:** the number of items that matched the format string.

  **Call shape [`SDL_vsscanf`](../../docs/core_catalog/bindings/text.lm2#L7443):**

  ```lm2
  text\sdl\vsscanf(input_text input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_string.c:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L1442) · [SDL_stdinc.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7b793038ed1152f).

- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L51)

  parse a base-10 numeric string into a 64-bit numeric value. Equivalent to apr_strtoi64(buf, (char**)NULL, 10).

  **Result:** The numeric value of the string.  On overflow, errno is set
  to ERANGE.  On success, errno is set to 0.

  **Call shape [`apr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L51):**

  ```lm2
  text\apr\atoi64(input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1816d53010ddb39e).

- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1074)

  Parse the C string `str` into a 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1074):**

  ```lm2
  text\apr\cstr_atoi(input_n input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_34cd3dcb19149a75).

- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L417)

  Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L417):**

  ```lm2
  text\apr\cstr_atoi64(input_n input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cfe5c5a79504024b).

- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L438)

  Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

  **Call shape [`apr_cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L438):**

  ```lm2
  text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67a569395887c8c2).

- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L792)

  Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

  **Call shape [`apr_cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L792):**

  ```lm2
  text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_edd19154dbe31d33).

- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L460)

  Convert a numeric string into an apr_off_t numeric value. *end breaks type safety; where *buf is const, *end needs to be declared as const in APR 2.0

  **Call shape [`apr_strtoff`](../../docs/core_catalog/bindings/text.lm2#L460):**

  ```lm2
  text\apr\strtoff(input_offset input_buf input_end input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dd159736f622e34).

- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L287)

  parse a numeric string into a 64-bit numeric value

  **Result:** The numeric value of the string.  On overflow, errno is set
  to ERANGE.  On success, errno is set to 0.

  **Call shape [`apr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L287):**

  ```lm2
  text\apr\strtoi64(input_buf input_end input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_512a8872340ea112).

- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L1020)

  Split a string into separate null-terminated tokens. The tokens are delimited in the string by one or more characters from the sep argument.

  **Result:** The next token from the string

  **Call shape [`apr_strtok`](../../docs/core_catalog/bindings/text.lm2#L1020):**

  ```lm2
  text\apr\strtok(input_str input_sep input_last)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d47d5b4be968b85e).

- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3397)

  **Call shape [`gb_strtok`](../../docs/core_catalog/bindings/text.lm2#L3397):**

  ```lm2
  text\gb\strtok(input_output input_src input_delimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_03c141618fd14d3b).

- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1495)

  **Call shape [`lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1495):**

  ```lm2
  text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c386dfe19cc64895).

- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1509)

  **Call shape [`lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1509):**

  ```lm2
  text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c9c6d0a2e021197d).

- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1447)

  **Call shape [`lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1447):**

  ```lm2
  text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_200a47fe616baea8).

- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1460)

  **Call shape [`lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1460):**

  ```lm2
  text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6d1f6cefc50d5e7f).

### Shortest and precise decimal forms

| Arguments | Meaning and use |
| --- | --- |
| `result`, `d`, `f`, `precision` | The floating-point number and Ryū output buffer. Precision sets decimal digits for fixed/exp variants; shortest variants choose the representation automatically. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L7065)

  **Call shape [`d2exp`](../../docs/core_catalog/bindings/text.lm2#L7065):**

  ```lm2
  text\ryu\d2exp(input_d input_precision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_11025e2f6345f24a).

- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L7104)

  **Call shape [`d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L7104):**

  ```lm2
  text\ryu\d2exp_buffered(input_d input_precision input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_77ce8f061c5aaffe).

- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7085)

  **Call shape [`d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7085):**

  ```lm2
  text\ryu\d2exp_buffered_n(input_d input_precision input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_cdbcbe22a8a84fae).

- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7071)

  **Call shape [`d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7071):**

  ```lm2
  text\ryu\d2fixed(input_d input_precision)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_b5fb26a82ffe72f5).

- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L7111)

  **Call shape [`d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L7111):**

  ```lm2
  text\ryu\d2fixed_buffered(input_d input_precision input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_72fc51554d93895d).

- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7092)

  **Call shape [`d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7092):**

  ```lm2
  text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_186a896bcd88ac05).

- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L7043)

  **Call shape [`d2s`](../../docs/core_catalog/bindings/text.lm2#L7043):**

  ```lm2
  text\ryu\d2s(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_fd0a3185c5797f11).

- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7133)

  **Call shape [`d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7133):**

  ```lm2
  text\ryu\d2s_buffered(input_f input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_ff5cc0f5708b61df).

- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7123)

  **Call shape [`d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7123):**

  ```lm2
  text\ryu\d2s_buffered_n(input_f input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_03546f11cfae0158).

- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L7053)

  **Call shape [`f2s`](../../docs/core_catalog/bindings/text.lm2#L7053):**

  ```lm2
  text\ryu\f2s(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_21c07d03e1e746aa).

- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7155)

  **Call shape [`f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7155):**

  ```lm2
  text\ryu\f2s_buffered(input_f input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_8caf7ed9e43a3908).

- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7145)

  **Call shape [`f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7145):**

  ```lm2
  text\ryu\f2s_buffered_n(input_f input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_f03718d55ca214de).

<a id="example-capi_03546f11cfae0158"></a>
#### Call template: `text\d2s_buffered_n`

Format the double value 1 into scientific shortest-round-trip form.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        double: f
        @char: result
        return: int
        run:
            return: text\d2s_buffered_n(f result)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `f` | `1.0` — An exactly representable double value. |
| `result` | A writable native char buffer with at least 25 bytes of capacity. |

The check expects the native result: `3`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| The first three bytes are ASCII 1E0; no terminator is promised by d2s_buffered_n. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[49, 69, 48]` |

[LMX example](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L55) · [LMX test](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L75)

Test execution status: `NOT_RUN`.

### Formatting into buffers or new strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `text` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | A formatting template and values, or a number with base radix. Buf receives text, strp an allocated string; callback/flush_func receives output chunks and user state. |

- [`text\asprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ce7cb7384a3cb7)

  This works exactly like asprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes in the newly-allocated string, not counting
  the null-terminator char, or a negative value on error.

  **Call form `SDL_asprintf`:** variadic arguments require a finite typed specialization

  Source: [SDL_stdinc.h:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4236) · [SDL_stdinc.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4263)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ce7cb7384a3cb7).

- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L7682)

  Convert an integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_itoa`](../../docs/core_catalog/bindings/text.lm2#L7682):**

  ```lm2
  text\sdl\itoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3454) · [SDL_stdinc.h:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f0bee43c199ca5f).

- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L7427)

  Convert a long long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_lltoa`](../../docs/core_catalog/bindings/text.lm2#L7427):**

  ```lm2
  text\sdl\lltoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3568) · [SDL_stdinc.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94acb0d997a0e048).

- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L7666)

  Convert a long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ltoa`](../../docs/core_catalog/bindings/text.lm2#L7666):**

  ```lm2
  text\sdl\ltoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3510) · [SDL_stdinc.h:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87ab87e440bb8324).

- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d)

  This works exactly like snprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes that should be written, not counting the
  null-terminator char, or a negative value on error.

  **Call form `SDL_snprintf`:** variadic arguments require a finite typed specialization; source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_stdinc.h:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4128) · [SDL_stdinc.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d).

- [`text\swprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683)

  This works exactly like swprintf() but doesn't require access to a C runtime.

  **Result:** the number of wide characters that should be written, not counting
  the null-terminator char, or a negative value on error.

  **Call form `SDL_swprintf`:** variadic arguments require a finite typed specialization; source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_stdinc.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4161) · [SDL_stdinc.h:4193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683).

- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L7731)

  Convert an unsigned integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_uitoa`](../../docs/core_catalog/bindings/text.lm2#L7731):**

  ```lm2
  text\sdl\uitoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3482) · [SDL_stdinc.h:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a733801d82d10395).

- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L7650)

  Convert an unsigned long long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ulltoa`](../../docs/core_catalog/bindings/text.lm2#L7650):**

  ```lm2
  text\sdl\ulltoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3596) · [SDL_stdinc.h:3622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932f2d84567e4f19).

- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L7634)

  Convert an unsigned long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ultoa`](../../docs/core_catalog/bindings/text.lm2#L7634):**

  ```lm2
  text\sdl\ultoa(input_value input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3538) · [SDL_stdinc.h:3564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b6256644deb7a31).

- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L7715)

  This works exactly like vasprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes in the newly-allocated string, not counting
  the null-terminator char, or a negative value on error.

  **Call shape [`SDL_vasprintf`](../../docs/core_catalog/bindings/text.lm2#L7715):**

  ```lm2
  text\sdl\vasprintf(input_strp input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4265) · [SDL_stdinc.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d283a1daa3984a0).

- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903)

  This works exactly like vsnprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes that should be written, not counting the
  null-terminator char, or a negative value on error.

  **Call form `SDL_vsnprintf`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_string.c:2131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L2131) · [SDL_stdinc.h:4195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903).

- [`text\vswprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab)

  This works exactly like vswprintf() but doesn't require access to a C runtime.

  **Result:** the number of wide characters that should be written, not counting
  the null-terminator char, or a negative value on error.

  **Call form `SDL_vswprintf`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  Source: [SDL_stdinc.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4215) · [SDL_stdinc.h:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab).

- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L771)

  create a string representation of an int, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_itoa`](../../docs/core_catalog/bindings/text.lm2#L771):**

  ```lm2
  text\apr\itoa(input_p input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_169b2b30c2c15c0e).

- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L757)

  create a string representation of a long, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_ltoa`](../../docs/core_catalog/bindings/text.lm2#L757):**

  ```lm2
  text\apr\ltoa(input_p input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba5a73ada0e04b16).

- [`text\psprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d)

  printf-style style printing routine. The data is output to a string allocated from a pool ... The arguments to use while printing the data

  **Result:** The new string

  **Call form `apr_psprintf`:** variadic arguments require a finite typed specialization

  Source: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d).

- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L578)

  printf-style style printing routine. The data is output to a string allocated from a pool

  **Result:** The new string

  **Call shape [`apr_pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L578):**

  ```lm2
  text\apr\pvsprintf(input_p input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b2950deafd0f3167).

- [`text\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119)

  snprintf routine based on apr_vformatter. This means it understands the same extensions. ... The arguments to use to fill out the format string.

  **Call form `apr_snprintf`:** variadic arguments require a finite typed specialization

  Source: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119).

- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L144)

  apr_vformatter() is a generic printf-style formatting routine with some extensions.

  **Call shape [`apr_vformatter`](../../docs/core_catalog/bindings/text.lm2#L144):**

  ```lm2
  text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c4088f2b6183da14).

- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L823)

  vsnprintf routine based on apr_vformatter. This means it understands the same extensions.

  **Call shape [`apr_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L823):**

  ```lm2
  text\apr\vsnprintf(input_buf input_len input_format input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_85f9c69ce458b4d0).

- [`text\bprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15)

  **Call form `gb_bprintf`:** variadic arguments require a finite typed specialization

  Source: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15).

- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3244)

  **Call shape [`gb_bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3244):**

  ```lm2
  text\gb\bprintf_va(input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_184b8d38dc4d0146).

- [`text\fprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726)

  **Call form `gb_fprintf`:** variadic arguments require a finite typed specialization

  Source: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726).

- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3309)

  **Call shape [`gb_fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3309):**

  ```lm2
  text\gb\fprintf_va(input_f input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8e819d5b3dbe4a5).

- [`text\printf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87)

  /////////////////////////////////////////////////////////////

  **Call form `gb_printf`:** variadic arguments require a finite typed specialization

  Source: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87).

- [`text\printf_err`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d)

  **Call form `gb_printf_err`:** variadic arguments require a finite typed specialization

  Source: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d).

- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3227)

  **Call shape [`gb_printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3227):**

  ```lm2
  text\gb\printf_err_va(input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7b0847eb18b859d).

- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L3233)

  **Call shape [`gb_printf_va`](../../docs/core_catalog/bindings/text.lm2#L3233):**

  ```lm2
  text\gb\printf_va(input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fead2e0709cc710a).

- [`text\gb\snprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca)

  **Call form `gb_snprintf`:** variadic arguments require a finite typed specialization

  Source: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca).

- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3344)

  **Call shape [`gb_snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3344):**

  ```lm2
  text\gb\snprintf_va(input_str input_n input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dcc9df44a241286a).

- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L8245)

  **Call shape [`stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L8245):**

  ```lm2
  text\stb\stbsp_set_separators(input_comma input_period)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c2548970fa8dcf88).

- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b)

  **Call form `stbsp_snprintf`:** variadic arguments require a finite typed specialization

  Source: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b).

- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111)

  **Call form `stbsp_sprintf`:** variadic arguments require a finite typed specialization

  Source: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111).

- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L8293)

  **Call shape [`stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L8293):**

  ```lm2
  text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4f546e3a07ae66df).

- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L8277)

  **Call shape [`stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L8277):**

  ```lm2
  text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_559c22560b0d2966).

- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L8263)

  **Call shape [`stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L8263):**

  ```lm2
  text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c77a61bc6bff860e).

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8 text, a code point or destination string. Out_codepoint receives a decoded character; replacement supplies a replacement character/string. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3117)

  **Call shape [`gb_string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3117):**

  ```lm2
  text\gb\string_append_rune(input_str input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0b53356c53fb5f1f).

- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L10209)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive.

  **Call shape [`utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L10209):**

  ```lm2
  text\utf8\utf8casecmp(input_src1 input_src2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_e6711380456bad58).

- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L10190)

  The position of the utf8 string needle in the utf8 string haystack, case insensitive.

  **Call shape [`utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L10190):**

  ```lm2
  text\utf8\utf8casestr(input_haystack input_needle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_232a6c001a15f2c5).

- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L10560)

  Append the utf8 string src onto the utf8 string dst.

  **Call shape [`utf8cat`](../../docs/core_catalog/bindings/text.lm2#L10560):**

  ```lm2
  text\utf8\utf8cat(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_2906612735113e7f).

- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10598)

  Write a codepoint to the given string, and return the address to the next place after the written codepoint. Pass how many bytes left in the buffer to n. If there is not enough space for the codepoint, this function returns null.

  **Call shape [`utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10598):**

  ```lm2
  text\utf8\utf8catcodepoint(input_str input_chr input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_4a78281581f3d204).

- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L10422)

  Find the first match of the utf8 codepoint chr in the utf8 string src.

  **Call shape [`utf8chr`](../../docs/core_catalog/bindings/text.lm2#L10422):**

  ```lm2
  text\utf8\utf8chr(input_src input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_886733e3c7c58baf).

- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L10216)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively.

  **Call shape [`utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L10216):**

  ```lm2
  text\utf8\utf8cmp(input_src1 input_src2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_35d7f1dc07c470be).

- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L10513)

  Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the next utf8 codepoint after the current one in str.

  **Call shape [`utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L10513):**

  ```lm2
  text\utf8\utf8codepoint(input_str input_out_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_39a4a737ac469144).

- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L10276)

  Calculates the size of the next utf8 codepoint in str.

  **Call shape [`utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L10276):**

  ```lm2
  text\utf8\utf8codepointcalcsize(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_ccb68f0c180bb2ef).

- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L10352)

  Returns the size of the given codepoint in bytes.

  **Call shape [`utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L10352):**

  ```lm2
  text\utf8\utf8codepointsize(input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_53f1a42c1a9d876a).

- [`text\utf8coll`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e)

  **Call form `utf8coll`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e).

- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L10567)

  Copy the utf8 string src onto the memory allocated in dst.

  **Call shape [`utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L10567):**

  ```lm2
  text\utf8\utf8cpy(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_fac68830b9d34f04).

- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L10242)

  Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints not from the utf8 string reject.

  **Call shape [`utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L10242):**

  ```lm2
  text\utf8\utf8cspn(input_src input_reject)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_635fb3bca4c57100).

- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L10253)

  Duplicate the utf8 string src by getting its size, malloc'ing a new buffer copying over the data, and returning that. Or 0 if malloc failed.

  **Call shape [`utf8dup`](../../docs/core_catalog/bindings/text.lm2#L10253):**

  ```lm2
  text\utf8\utf8dup(input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_02dc4a6cd8914159).

- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L10384)

  Duplicate the utf8 string src by getting its size, calling alloc_func_ptr to copy over data to a new buffer, and returning that. Or 0 if alloc_func_ptr returned null.

  **Call shape [`utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L10384):**

  ```lm2
  text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_bf9266591a899e9c).

- [`text\utf8fry`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f)

  **Call form `utf8fry`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f).

- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L10336)

  Returns 1 if the given character is lowercase, or 0 if it is not.

  **Call shape [`utf8islower`](../../docs/core_catalog/bindings/text.lm2#L10336):**

  ```lm2
  text\utf8\utf8islower(input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6cdf68dd97272057).

- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L10342)

  Returns 1 if the given character is uppercase, or 0 if it is not.

  **Call shape [`utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L10342):**

  ```lm2
  text\utf8\utf8isupper(input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_b5e22c2dc6c171c2).

- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L10286)

  Number of utf8 codepoints in the utf8 string str, excluding the null terminating byte.

  **Call shape [`utf8len`](../../docs/core_catalog/bindings/text.lm2#L10286):**

  ```lm2
  text\utf8\utf8len(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_4fda53d8fdb7c33c).

- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L10319)

  Transform the given string into all lowercase codepoints.

  **Call shape [`utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L10319):**

  ```lm2
  text\utf8\utf8lwr(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_0e0831e3724ca341).

- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10362)

  Make a codepoint lower case if possible.

  **Call shape [`utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10362):**

  ```lm2
  text\utf8\utf8lwrcodepoint(input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_e81d3fcc84c908a8).

- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L10581)

  Given a null-terminated string, makes the string valid by replacing invalid codepoints with a 1-byte replacement. Returns 0 on success.

  **Call shape [`utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L10581):**

  ```lm2
  text\utf8\utf8makevalid(input_str input_replacement)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_972e0758a5a5fff8).

- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L10400)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive. Checking at most n bytes of each utf8 string.

  **Call shape [`utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L10400):**

  ```lm2
  text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_d41ec3b26ed672ad).

- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L10537)

  Append the utf8 string src onto the utf8 string dst, writing at most n+1 bytes. Can produce an invalid utf8 string if n falls partway through a utf8 codepoint.

  **Call shape [`utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L10537):**

  ```lm2
  text\utf8\utf8ncat(input_dst input_src input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_9ffd9125ac9cdca7).

- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L10409)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively. Checking at most n bytes of each utf8 string.

  **Call shape [`utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L10409):**

  ```lm2
  text\utf8\utf8ncmp(input_src1 input_src2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_cde14fea8273125d).

- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L10547)

  Copy the utf8 string src onto the memory allocated in dst. Copies at most n bytes. If n falls partway through a utf8 codepoint, or if dst doesn't have enough room for a null terminator, the final string will be cut short to preserve utf8 validity.

  **Call shape [`utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L10547):**

  ```lm2
  text\utf8\utf8ncpy(input_dst input_src input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_aec90389b03506c1).

- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L10449)

  Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

  **Call shape [`utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L10449):**

  ```lm2
  text\utf8\utf8ndup(input_src input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6b3da43c17b9d43c).

- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L10499)

  Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

  **Call shape [`utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L10499):**

  ```lm2
  text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_f049d65b26e393db).

- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L10461)

  Similar to utf8len, except that only at most n bytes of src are looked.

  **Call shape [`utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L10461):**

  ```lm2
  text\utf8\utf8nlen(input_str input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_c987edc43b55b993).

- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L10469)

  Similar to utf8size, except that only at most n bytes of src are looked and the null terminating byte is excluded.

  **Call shape [`utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L10469):**

  ```lm2
  text\utf8\utf8nsize_lazy(input_str input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_b5f9fa92914e7c0e).

- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L10481)

  Similar to utf8valid, except that only at most n bytes of src are looked.

  **Call shape [`utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L10481):**

  ```lm2
  text\utf8\utf8nvalid(input_str input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_1b75e8745ea98eec).

- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L10266)

  Locates the first occurrence in the utf8 string str of any byte in the utf8 string accept, or 0 if no match was found.

  **Call shape [`utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L10266):**

  ```lm2
  text\utf8\utf8pbrk(input_str input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6d5a7259e943a550).

- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L10435)

  Find the last match of the utf8 codepoint chr in the utf8 string src.

  **Call shape [`utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L10435):**

  ```lm2
  text\utf8\utf8rchr(input_src input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_8fd7400b89d99c6b).

- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10521)

  Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the previous utf8 codepoint before the current one in str.

  **Call shape [`utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10521):**

  ```lm2
  text\utf8\utf8rcodepoint(input_str input_out_codepoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_7f0cca0d23648775).

- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L10292)

  Number of bytes in the utf8 string str, including the null terminating byte.

  **Call shape [`utf8size`](../../docs/core_catalog/bindings/text.lm2#L10292):**

  ```lm2
  text\utf8\utf8size(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_c88f69cfeff3c4d1).

- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L10298)

  Similar to utf8size, except that the null terminating byte is excluded.

  **Call shape [`utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L10298):**

  ```lm2
  text\utf8\utf8size_lazy(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_1cdde520273e7e30).

- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L10229)

  Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints from the utf8 string accept.

  **Call shape [`utf8spn`](../../docs/core_catalog/bindings/text.lm2#L10229):**

  ```lm2
  text\utf8\utf8spn(input_src input_accept)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_2ac0db37a43cd112).

- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L10197)

  The position of the utf8 string needle in the utf8 string haystack.

  **Call shape [`utf8str`](../../docs/core_catalog/bindings/text.lm2#L10197):**

  ```lm2
  text\utf8\utf8str(input_haystack input_needle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_f4cc4fb5c2d48869).

- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L10325)

  Transform the given string into all uppercase codepoints.

  **Call shape [`utf8upr`](../../docs/core_catalog/bindings/text.lm2#L10325):**

  ```lm2
  text\utf8\utf8upr(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_7e21b60a12aeec03).

- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10368)

  Make a codepoint upper case if possible.

  **Call shape [`utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L10368):**

  ```lm2
  text\utf8\utf8uprcodepoint(input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6a51423fc7c61027).

- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L10308)

  Return 0 on success, or the position of the invalid utf8 codepoint on failure.

  **Call shape [`utf8valid`](../../docs/core_catalog/bindings/text.lm2#L10308):**

  ```lm2
  text\utf8\utf8valid(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_35a450c3f204b811).

<a id="example-capi_53f1a42c1a9d876a"></a>
### Call template: `text\utf8codepointsize`

Calculate the three-byte UTF-8 width of Unicode U+20AC, the euro sign.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.utf8_int32_t: chr
        return: size_t
        run:
            return: text\utf8codepointsize(chr)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `chr` | `8364` — A valid Unicode scalar value U+20AC. |

Conditions of this example:

- Supply a valid scalar value. This width helper is not a standalone validator for negative values, surrogates or values beyond Unicode's maximum.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L60)

Test execution status: `NOT_RUN`.
