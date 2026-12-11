# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9487) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1358) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3224) | Memory, strings, containers, files and system services. |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2) · [Example](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8126) | Shortest round-trip binary-floating-point conversion plus fixed/exponential formatting. |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9565) | Match a compact subset of regular expressions and report both the match position and length. |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3891) | Intern byte strings in a shared reference-counted table so equal strings can share identity. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L17) | Pool-allocated strings, escaping, splitting and formatting. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8270) | Portable string functions, formatting and UTF-8 conversion. |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_paths_utf8.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L11740) | UTF-8 string helpers distinguish code points from the number of bytes needed to encode them. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8562)

  Get an ASCII string representation for a given SDL_GUID.

  **Call shape [`SDL_GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8562):**

  ```lm2
  text\sdl\GUIDToString(input_guid input_pszGUID input_cbGUID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert the guid to a printable string

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StringToGUID

  </details>

  **C implementation:** [SDL_guid.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=en#line-24)

  Source: [SDL_guid.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L23) · [SDL_guid.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64fb8c7491bb3890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GUIDToString](https://wiki.libsdl.org/SDL3/SDL_GUIDToString) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8921)

  Report the user's preferred locale.

  **Result:** a NULL terminated array of locale pointers, or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8921):**

  ```lm2
  text\sdl\GetPreferredLocales(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returned language strings are in the format xx, where 'xx' is an ISO-639
  language specifier (such as "en" for English, "de" for German, etc).
  Country strings are in the format YY, where "YY" is an ISO-3166 country
  code (such as "US" for the United States, "CA" for Canada, etc). Country
  might be NULL if there's no specific guidance on them (so you might get {
  "en", "US" } for American English, but { "en", NULL } means "English
  language, generically"). Language strings are never NULL, except to
  terminate the array.

  Please note that not all of these strings are 2 characters; some are three
  or more.

  The returned list of locales are in the order of the user's preference. For
  example, a German citizen that is fluent in US English and knows enough
  Japanese to navigate around Tokyo might have a list like: { "de", "en_US",
  "jp", NULL }. Someone from England might prefer British English (where
  "color" is spelled "colour", etc), but will settle for anything like it: {
  "en_GB", "en", NULL }.

  This function returns NULL on error, including when the platform does not
  supply this information at all.

  This might be a "slow" call that has to query the operating system. It's
  best to ask for this once and save the results. However, this list can
  change, usually because the user has changed a system preference outside of
  your program; SDL will send an SDL_EVENT_LOCALE_CHANGED event in this case,
  if possible, and you can call this function again to get an updated copy of
  preferred locales.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_locale.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Flocale%2FSDL_locale.c&lang=en#line-101)

  Source: [SDL_locale.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L66) · [SDL_locale.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ce9f47b67ae0fb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPreferredLocales](https://wiki.libsdl.org/SDL3/SDL_GetPreferredLocales) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8361)

  Convert a GUID string into a SDL_GUID structure.

  **Result:** a SDL_GUID structure.

  **Call shape [`SDL_StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8361):**

  ```lm2
  text\sdl\StringToGUID(input_pchGUID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Performs no error checking. If this function is given a string containing
  an invalid GUID, the function will silently succeed, but the GUID generated
  will not be useful.

  convert the string version of a guid to the struct

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GUIDToString

  </details>

  **C implementation:** [SDL_guid.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=en#line-69)

  Source: [SDL_guid.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/SDL_guid.c#L68) · [SDL_guid.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9f475d96619e219).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StringToGUID](https://wiki.libsdl.org/SDL3/SDL_StringToGUID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L8445)

  This works exactly like strlen() but doesn't require access to a C runtime.

  **Result:** the length (in bytes, excluding the null terminator) of `src`.

  **Call shape [`SDL_strlen`](../../docs/core_catalog/bindings/text.lm2#L8445):**

  ```lm2
  text\sdl\strlen(input_str)
  ```

  <a id="worked-capi_5e6e3e983070e685"></a>
  **LMX example · `SDL_strlen`**

  Measure the C string LMX before copying. Reserve one additional byte for the terminator.

  ```lm2
  TitleStorage:
      const_char_ptr: title
      return: size_t
      run:
          size_t: length text\sdl\strlen(title)
          return: length + 1
  ```

  The text length is 3 bytes and the buffer size is 4.

  <details>
  <summary>Details from the library documentation</summary>

  Counts the bytes in `str`, excluding the null terminator.

  If you need the length of a UTF-8 string, consider using SDL_utf8strlen().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strnlen
  sa: SDL_utf8strlen
  sa: SDL_utf8strnlen

  </details>

  **C implementation:** [SDL_string.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-724)

  Source: [SDL_stdinc.h:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3019) · [SDL_stdinc.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e6e3e983070e685).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strlen](https://wiki.libsdl.org/SDL3/SDL_strlen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L8894)

  Convert a string to lowercase.

  **Result:** the `str` pointer passed into this function.

  **Call shape [`SDL_strlwr`](../../docs/core_catalog/bindings/text.lm2#L8894):**

  ```lm2
  text\sdl\strlwr(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only convert ASCII
  values 'A' through 'Z' to lowercase.

  This function operates on a null-terminated string of bytes--even if it is
  malformed UTF-8!--and converts ASCII characters 'A' through 'Z' to their
  lowercase equivalents in-place, returning the original `str` pointer.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strupr

  </details>

  **C implementation:** [SDL_string.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1057)

  Source: [SDL_stdinc.h:3233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3233) · [SDL_stdinc.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ef971e09b8ea2b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strlwr](https://wiki.libsdl.org/SDL3/SDL_strlwr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L8753)

  This works exactly like strnlen() but doesn't require access to a C runtime.

  **Result:** the length (in bytes, excluding the null terminator) of `src` but
  never more than `maxlen`.

  **Call shape [`SDL_strnlen`](../../docs/core_catalog/bindings/text.lm2#L8753):**

  ```lm2
  text\sdl\strnlen(input_str input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Counts up to a maximum of `maxlen` bytes in `str`, excluding the null
  terminator.

  If you need the length of a UTF-8 string, consider using SDL_utf8strnlen().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strlen
  sa: SDL_utf8strlen
  sa: SDL_utf8strnlen

  </details>

  **C implementation:** [SDL_string.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-737)

  Source: [SDL_stdinc.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3039) · [SDL_stdinc.h:3061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ba9a6cc0aff561f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strnlen](https://wiki.libsdl.org/SDL3/SDL_strnlen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L8578)

  Search a string, up to n bytes, for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strnstr`](../../docs/core_catalog/bindings/text.lm2#L8578):**

  ```lm2
  text\sdl\strnstr(input_haystack input_needle input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search ends once it finds the requested substring, or a null terminator
  byte to end the string, or `maxlen` bytes have been examined. It is
  possible to use this function on a string without a null terminator.

  Note that this looks for strings of _bytes_, not _characters_, so it's
  legal to search for malformed and incomplete UTF-8 sequences.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1105)

  Source: [SDL_stdinc.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3313) · [SDL_stdinc.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3334)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87cd76834fe8600b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strnstr](https://wiki.libsdl.org/SDL3/SDL_strnstr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8401)

  Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.

  **Result:** A pointer to the location, in str, of the first occurrence of a
  character present in the breakset, or NULL if none is found.

  **Call shape [`SDL_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8401):**

  ```lm2
  text\sdl\strpbrk(input_str input_breakset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-2479)

  Source: [SDL_stdinc.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3954) · [SDL_stdinc.h:3970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3970)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8af9146a5dc659b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strpbrk](https://wiki.libsdl.org/SDL3/SDL_strpbrk) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L8901)

  Reverse a string's contents.

  **Result:** `str`.

  **Call shape [`SDL_strrev`](../../docs/core_catalog/bindings/text.lm2#L8901):**

  ```lm2
  text\sdl\strrev(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This reverses a null-terminated string in-place. Only the content of the
  string is reversed; the null-terminator character remains at the end of the
  reversed string.

  **WARNING**: This function reverses the _bytes_ of the string, not the
  codepoints. If `str` is a UTF-8 string with Unicode codepoints > 127, this
  will ruin the string data. You should only use this function on strings
  that are completely comprised of low ASCII characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1029)

  Source: [SDL_stdinc.h:3191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3191) · [SDL_stdinc.h:3210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3210)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02806256cc84c5fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strrev](https://wiki.libsdl.org/SDL3/SDL_strrev) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L8908)

  Convert a string to uppercase.

  **Result:** the `str` pointer passed into this function.

  **Call shape [`SDL_strupr`](../../docs/core_catalog/bindings/text.lm2#L8908):**

  ```lm2
  text\sdl\strupr(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only convert ASCII
  values 'A' through 'Z' to uppercase.

  This function operates on a null-terminated string of bytes--even if it is
  malformed UTF-8!--and converts ASCII characters 'a' through 'z' to their
  uppercase equivalents in-place, returning the original `str` pointer.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strlwr

  </details>

  **C implementation:** [SDL_string.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1047)

  Source: [SDL_stdinc.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3212) · [SDL_stdinc.h:3231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3231)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbb5fa5fe0f3a90b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strupr](https://wiki.libsdl.org/SDL3/SDL_strupr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1231)

  Parse the C string `str` into an unsigned 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1231):**

  ```lm2
  text\apr\cstr_atoui(input_n input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The behaviour otherwise is as described for apr_cstr_strtoui64(),
  including the upper limit of APR_INT64_MAX.

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-345)

  Source: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_11cb29a87809e0b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L910)

  Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L910):**

  ```lm2
  text\apr\cstr_atoui64(input_n input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The behaviour otherwise is as described for apr_cstr_strtoui64(),
  including the upper limit of APR_INT64_MAX.

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-340)

  Source: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ccf274db4b6e1781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L191)

  Return the number of line breaks in `msg`, allowing any kind of newline termination (CR, LF, CRLF, or LFCR), even inconsistent.

  **Call shape [`apr_cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L191):**

  ```lm2
  text\apr\cstr_count_newlines(input_msg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-150)

  Source: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ce193ffa5ddc0802).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L240)

  Skip the common prefix `prefix` from the C string `str`, and return a pointer to the next character after the prefix. Return `NULL` if `str` does not start with `prefix.`

  **Call shape [`apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L240):**

  ```lm2
  text\apr\cstr_skip_prefix(input_str input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-390)

  Source: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_75435625dd422052).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L202)

  return the final element of the pathname

  **Result:** the final element of the path

  **Call shape [`apr_filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L202):**

  ```lm2
  text\apr\filepath_name_get(input_pathname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example:
  "/foo/bar/gum"    -> "gum"
  "/foo/bar/gum/"   -> ""
  "gum"             -> "gum"
  "bs\\path\\stuff" -> "stuff"

  </details>

  **C implementation:** [apr_cpystrn.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-198)

  Source: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f37ebe768a936a24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L599)

  create a string representation of an apr_off_t, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L599):**

  ```lm2
  text\apr\off_t_toa(input_p input_n)
  ```

  **C implementation:** [apr_strings.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-408)

  Source: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2ef87a3e55c4c66f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L266)

  Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string. All negative sizes report ' - ', apr_strfsize only formats positive values.

  **Result:** The buf passed to apr_strfsize()

  **Call shape [`apr_strfsize`](../../docs/core_catalog/bindings/text.lm2#L266):**

  ```lm2
  text\apr\strfsize(input_size input_buf)
  ```

  **C implementation:** [apr_strings.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-432)

  Source: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_179fb7f14ebef23d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3265)

  **Call shape [`gb_str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3265):**

  ```lm2
  text\gb\str_has_prefix(input_str input_prefix)
  ```

  **Implementation in header:** [gb.h:6239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6239)

  Source: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_57ec3afb230fcc1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_has_prefix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3276)

  **Call shape [`gb_str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3276):**

  ```lm2
  text\gb\str_has_suffix(input_str input_suffix)
  ```

  **Implementation in header:** [gb.h:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6248)

  Source: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8dba916a44c03beb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_has_suffix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3472)

  **Call shape [`gb_str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3472):**

  ```lm2
  text\gb\str_to_f32(input_str input_end_ptr)
  ```

  **Implementation in header:** [gb.h:6445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6445)

  Source: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e0a79d9ca70bd0e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_f32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3483)

  **Call shape [`gb_str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3483):**

  ```lm2
  text\gb\str_to_f64(input_str input_end_ptr)
  ```

  **Implementation in header:** [gb.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6451)

  Source: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_18c392bb3b23d5f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3497)

  **Call shape [`gb_str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3497):**

  ```lm2
  text\gb\str_to_i64(input_str input_end_ptr input_base)
  ```

  **Implementation in header:** [gb.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6379)

  Source: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_09c2eeffd17a9b50).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3511)

  Make better

  **Call shape [`gb_str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3511):**

  ```lm2
  text\gb\str_to_u64(input_str input_end_ptr input_base)
  ```

  **Implementation in header:** [gb.h:6362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6362)

  Source: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_33bbfba2dc5ca20f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3399)

  **Call shape [`gb_string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3399):**

  ```lm2
  text\gb\string_capacity(input_str)
  ```

  **Implementation in header:** [gb.h:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6581)

  Source: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b8862383050ce3d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_capacity](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L3353)

  **Call shape [`gb_string_clear`](../../docs/core_catalog/bindings/text.lm2#L3353):**

  ```lm2
  text\gb\string_clear(input_str)
  ```

  **Implementation in header:** [gb.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6592)

  Source: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e81e03c7f682a3b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_clear](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L3358)

  **Call shape [`gb_string_free`](../../docs/core_catalog/bindings/text.lm2#L3358):**

  ```lm2
  text\gb\string_free(input_str)
  ```

  **Implementation in header:** [gb.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6570)

  Source: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c8e3e369da87deb5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L3404)

  **Call shape [`gb_string_length`](../../docs/core_catalog/bindings/text.lm2#L3404):**

  ```lm2
  text\gb\string_length(input_str)
  ```

  **Implementation in header:** [gb.h:6580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6580)

  Source: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cf1b3d794194c742).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L3552)

  **Call shape [`gb_string_make`](../../docs/core_catalog/bindings/text.lm2#L3552):**

  ```lm2
  text\gb\string_make(input_a input_str)
  ```

  **Implementation in header:** [gb.h:6542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6542)

  Source: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_49cac947d39ce7ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

  <a id="scenario-more_systems_gb_string_growth"></a>
  **Grow a string that owns its storage**

  Create “Moon” with a gb allocator and append “ base”. Growing the string may move its storage, so retain the returned address.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsGbStringGrowth:
      return: int
      run:
          text\gb\gbString: caption text\gb\string_make(os\memory\gb\heap_allocator() "Moon")
          Standard\assert(caption != 0)
          caption := text\gb\string_appendc(caption " base")
          Standard\assert(caption != 0 && text\gb\string_length(caption) = 9)
          Standard\assert(Standard\strcmp(caption "Moon base") = 0)
          text\gb\string_free(caption)
          Standard\puts("gb string = Moon base; length = 9")
          return: 0
  ```

  The result is “Moon base”, nine bytes long. Release it with gb_string_free, which uses the allocator stored with the string.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.lm3&lang=en&ref=main#line-1)

- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3566)

  **Call shape [`gb_string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3566):**

  ```lm2
  text\gb\string_make_length(input_a input_str input_num_bytes)
  ```

  **Implementation in header:** [gb.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6547)

  Source: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d98125c1d20d1e5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3590)

  **Call shape [`gb_string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3590):**

  ```lm2
  text\gb\string_make_reserve(input_a input_capacity)
  ```

  **Implementation in header:** [gb.h:6521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6521)

  Source: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a43dbb961e55faa3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_reserve](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L3614)

  **Call shape [`gb_string_set`](../../docs/core_catalog/bindings/text.lm2#L3614):**

  ```lm2
  text\gb\string_set(input_str input_cstr)
  ```

  **Implementation in header:** [gb.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6637)

  Source: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d7619a4dec9efe60).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L3285)

  **Call shape [`gb_strlen`](../../docs/core_catalog/bindings/text.lm2#L3285):**

  ```lm2
  text\gb\strlen(input_str)
  ```

  **Implementation in header:** [gb.h:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6085)

  Source: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a6600473b2590246).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L3460)

  **Call shape [`gb_strnlen`](../../docs/core_catalog/bindings/text.lm2#L3460):**

  ```lm2
  text\gb\strnlen(input_str input_max_len)
  ```

  **Implementation in header:** [gb.h:6107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6107)

  Source: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ffb6610e92d49c9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L3786)

  **Call shape [`gb_strrev`](../../docs/core_catalog/bindings/text.lm2#L3786):**

  ```lm2
  text\gb\strrev(input_str)
  ```

  **Implementation in header:** [gb.h:6202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6202)

  Source: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ff9f806096e28d68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strrev](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1374)

  **Call shape [`lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1374):**

  ```lm2
  text\ea_libc\lmx_ea_strcoll(input_a input_b)
  ```

  **C implementation:** [strcoll.c:3 (strcoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b424c41a817776bd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1436)

  **Call shape [`lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1436):**

  ```lm2
  text\ea_libc\lmx_ea_strlen(input_s)
  ```

  **C implementation:** [strlen.c:77 (strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=en#line-77)

  Source: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_0dafa6ac0fc5efb1).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1611)

  **Call shape [`lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1611):**

  ```lm2
  text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
  ```

  **C implementation:** [strnlen.c:21 (strnlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=en#line-21)

  Source: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b65c4b69b25773d0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1548)

  **Call shape [`lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1548):**

  ```lm2
  text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
  ```

  **C implementation:** [strnstr.c:48 (strnstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=en#line-48)

  Source: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_b87fbb57672d5fc6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1385)

  **Call shape [`lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1385):**

  ```lm2
  text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
  ```

  **C implementation:** [strpbrk.c:3 (strpbrk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a052a2f5cfd18d9c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3945)

  Intern a string.

  **Result:** Result of operation, if not OK then the value pointed
  to by `ret` will not be valid.

  **Call shape [`lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3945):**

  ```lm2
  text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Take a copy of the string data referred to by `s` and `slen` and
  intern it.  The resulting ::lwc_string can be used for simple and
  caseless comparisons by ::lwc_string_isequal and
  ::lwc_string_caseless_isequal respectively.

  note: The memory pointed to by `s` is not referenced by the result.
  note: If the string was already present, its reference count is
  incremented rather than allocating more memory.

  note: The returned string is currently NULL-terminated but this
  will not necessarily be the case in future.  Try not to rely
  on it.

  </details>

  **C implementation:** [libwapcaplet.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-143)

  Source: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_6ed903f5d6d05d4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_intern_string](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

  <a id="scenario-more_data_wapcaplet_intern"></a>
  **Compare interned names**

  Interning stores equal strings in a shared entry. Obtain two color names and one COLOR name, then compare the names without case sensitivity.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libwapcaplet.lm2"

  WapcapletIntern:
      return: int
      run:
          @text\libwapcaplet\lwc_string: first
          @text\libwapcaplet\lwc_string: again
          @text\libwapcaplet\lwc_string: upper
          native_bool: equal false
          Standard\assert(text\lwc_intern_string("color", 5, @first) = WapcapletNative\lwc_error_ok())
          Standard\assert(text\lwc_intern_string("color", 5, @again) = WapcapletNative\lwc_error_ok())
          Standard\assert(text\lwc_intern_string("COLOR", 5, @upper) = WapcapletNative\lwc_error_ok())
          Standard\assert(first = again)
          Standard\assert(text\lwc_string_caseless_isequal(first, upper, @equal) = WapcapletNative\lwc_error_ok() && equal)
          WapcapletNative\unref(first)
          WapcapletNative\unref(again)
          WapcapletNative\unref(upper)
          Standard\puts("shared name: color; case-insensitive match")
          return: 0
  ```

  Equal names share an address and the comparison with COLOR succeeds. Release every acquired reference; the shared entry is removed with its last reference.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.lm3&lang=en&ref=main#line-1)

- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3957)

  Iterate the context and return every string in it.

  **Call shape [`lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3957):**

  ```lm2
  text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If there are no strings found in the context, then this has the
  side effect of removing the global context which will reduce the
  chances of false-positives on leak checkers.

  * Iteration ***

  </details>

  **C implementation:** [libwapcaplet.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-270)

  Source: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_e1a5f51567a009c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_iterate_strings](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)

- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L4040)

  Destroy an unreffed lwc_string.

  **Call shape [`lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L4040):**

  ```lm2
  text\libwapcaplet\lwc_string_destroy(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This destroys an lwc_string whose reference count indicates that it should be.

  </details>

  **C implementation:** [libwapcaplet.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-187)

  Source: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_5c3711198e4ab1eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_destroy](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L4031)

  Increment the reference count on an lwc_string.

  **Result:** The string pointer to use in your new data structure.

  **Upstream example:**

  ```c
    myobject->str = lwc_string_ref(myparent->str);
  ```

  **Call shape [`lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L4031):**

  ```lm2
  text\libwapcaplet\lwc_string_ref(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This increases the reference count on the given string. You should
  use this when copying a string pointer into a persistent data
  structure.

  note: Use this if copying the string and intending both sides to retain
  ownership.

  </details>

  **Implementation in header:** [libwapcaplet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-140)

  Source: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_2f48884dda930af0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_ref](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### LMX example · `lwc_intern_string`

Supply the three bytes `LMX` and a null pointer slot. Interning lets equal names reuse a shared string.

```lm2
SharedName:
    const_char_ptr: letters
    @@text\libwapcaplet\lwc_string: result
    return: text\libwapcaplet\lwc_error
    run:
        size_t: length 3
        return: text\libwapcaplet\lwc_intern_string(letters length result)
```

Status 0 indicates that `result` holds a string reference. Release it with `lwc_string_unref` when finished.

[`lwc_intern_string`](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_6ed903f5d6d05d4f) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L63) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L90)

**Practical examples**

- [Compare interned names](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#scenario-more_data_wapcaplet_intern)

<a id="purpose-classification"></a>
## Character classes and case

Predicates classify a character as a digit, letter, whitespace or punctuation. Byte and Unicode interfaces take different units; case conversion follows the selected family.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | A tested character or source/destination for case conversion; hash/ret receives the corresponding string-query result. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L8457)

  Query if a character is alphabetic (a letter) or a number.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isalnum`](../../docs/core_catalog/bindings/text.lm2#L8457):**

  ```lm2
  text\sdl\isalnum(input_x)
  ```

  <a id="worked-capi_a9bfb391305fb3ac"></a>
  **LMX example · `SDL_isalnum`**

  Pass the ASCII code 55 for digit 7. Test whether it is a letter or a digit.

  ```lm2
  WordCharacter:
      return: int
      run:
          int: code 55
          int: result text\sdl\isalnum(code)
          return: result != 0
  ```

  The digit passes the test. A space would fail it.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  for English 'a-z', 'A-Z', and '0-9' as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-512)

  Source: [SDL_stdinc.h:2198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2198) · [SDL_stdinc.h:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9bfb391305fb3ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isalnum](https://wiki.libsdl.org/SDL3/SDL_isalnum) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L8464)

  Query if a character is alphabetic (a letter).

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isalpha`](../../docs/core_catalog/bindings/text.lm2#L8464):**

  ```lm2
  text\sdl\isalpha(input_x)
  ```

  <a id="worked-capi_e645c52567fb6a75"></a>
  **LMX example · `SDL_isalpha`**

  Only letters are allowed. Check a hyphen, ASCII code 45.

  ```lm2
  LetterCheck:
      return: int
      run:
          int: ascii 45
          return: text\sdl\isalpha(ascii)
  ```

  The result is zero, so the hyphen fails the check.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  for English 'a-z' and 'A-Z' as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-511)

  Source: [SDL_stdinc.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2183) · [SDL_stdinc.h:2196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e645c52567fb6a75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isalpha](https://wiki.libsdl.org/SDL3/SDL_isalpha) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L8471)

  Report if a character is blank (a space or tab).

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isblank`](../../docs/core_catalog/bindings/text.lm2#L8471):**

  ```lm2
  text\sdl\isblank(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  0x20 (space) or 0x9 (tab) as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-524)

  Source: [SDL_stdinc.h:2213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2213) · [SDL_stdinc.h:2226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aefc4708b2ead90a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isblank](https://wiki.libsdl.org/SDL3/SDL_isblank) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8478)

  Report if a character is a control character.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8478):**

  ```lm2
  text\sdl\iscntrl(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  0 through 0x1F, and 0x7F, as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-521)

  Source: [SDL_stdinc.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2228) · [SDL_stdinc.h:2241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3839f39892d142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_iscntrl](https://wiki.libsdl.org/SDL3/SDL_iscntrl) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L8485)

  Report if a character is a numeric digit.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isdigit`](../../docs/core_catalog/bindings/text.lm2#L8485):**

  ```lm2
  text\sdl\isdigit(input_x)
  ```

  <a id="worked-capi_49ec1769a1b6a84b"></a>
  **LMX example · `SDL_isdigit`**

  Check whether byte 55 represents a decimal digit.

  ```lm2
  DigitCheck:
      return: int
      run:
          int: ascii 55
          return: text\sdl\isdigit(ascii)
  ```

  It is the ASCII code for `7`. The result is nonzero.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  '0' (0x30) through '9' (0x39), as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-513)

  Source: [SDL_stdinc.h:2243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2243) · [SDL_stdinc.h:2256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ec1769a1b6a84b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isdigit](https://wiki.libsdl.org/SDL3/SDL_isdigit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L8492)

  Report if a character is any "printable" except space.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isgraph`](../../docs/core_catalog/bindings/text.lm2#L8492):**

  ```lm2
  text\sdl\isgraph(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Be advised that "printable" has a definition that goes back to text
  terminals from the dawn of computing, making this a sort of special case
  function that is not suitable for Unicode (or most any) text management.

  **WARNING**: Regardless of system locale, this is equivalent to
  `(SDL_isprint(x)) && ((x) != ' ')`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isprint

  </details>

  **C implementation:** [SDL_stdlib.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-520)

  Source: [SDL_stdinc.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2362) · [SDL_stdinc.h:2381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2381)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f69944795af7c45c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isgraph](https://wiki.libsdl.org/SDL3/SDL_isgraph) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L8499)

  Report if a character is lower case.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_islower`](../../docs/core_catalog/bindings/text.lm2#L8499):**

  ```lm2
  text\sdl\islower(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  'a' through 'z' as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-518)

  Source: [SDL_stdinc.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2328) · [SDL_stdinc.h:2341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2341)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dce6d7d93f491222).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_islower](https://wiki.libsdl.org/SDL3/SDL_islower) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L8506)

  Report if a character is "printable".

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isprint`](../../docs/core_catalog/bindings/text.lm2#L8506):**

  ```lm2
  text\sdl\isprint(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Be advised that "printable" has a definition that goes back to text
  terminals from the dawn of computing, making this a sort of special case
  function that is not suitable for Unicode (or most any) text management.

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  ' ' (0x20) through '~' (0x7E) as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-519)

  Source: [SDL_stdinc.h:2343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2343) · [SDL_stdinc.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fb2598ea2d618c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isprint](https://wiki.libsdl.org/SDL3/SDL_isprint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L8513)

  Report if a character is a punctuation mark.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_ispunct`](../../docs/core_catalog/bindings/text.lm2#L8513):**

  ```lm2
  text\sdl\ispunct(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this is equivalent to
  `((SDL_isgraph(x)) && (!SDL_isalnum(x)))`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_isgraph
  sa: SDL_isalnum

  </details>

  **C implementation:** [SDL_stdlib.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-515)

  Source: [SDL_stdinc.h:2273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2273) · [SDL_stdinc.h:2289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_949dbb37f55efcb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ispunct](https://wiki.libsdl.org/SDL3/SDL_ispunct) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L8520)

  Report if a character is whitespace.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isspace`](../../docs/core_catalog/bindings/text.lm2#L8520):**

  ```lm2
  text\sdl\isspace(input_x)
  ```

  <a id="worked-capi_139e67dc32d16993"></a>
  **LMX example · `SDL_isspace`**

  Identify a tab separating two fields. Its ASCII code is 9.

  ```lm2
  FieldSpace:
      return: int
      run:
          int: ascii 9
          return: text\sdl\isspace(ascii)
  ```

  The nonzero result identifies a whitespace character.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat the
  following ASCII values as true:

  - space (0x20)
  - tab (0x09)
  - newline (0x0A)
  - vertical tab (0x0B)
  - form feed (0x0C)
  - return (0x0D)

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-516)

  Source: [SDL_stdinc.h:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2291) · [SDL_stdinc.h:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_139e67dc32d16993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isspace](https://wiki.libsdl.org/SDL3/SDL_isspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L8527)

  Report if a character is upper case.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isupper`](../../docs/core_catalog/bindings/text.lm2#L8527):**

  ```lm2
  text\sdl\isupper(input_x)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  'A' through 'Z' as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-517)

  Source: [SDL_stdinc.h:2313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2313) · [SDL_stdinc.h:2326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2326)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b75543ca3c56666).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isupper](https://wiki.libsdl.org/SDL3/SDL_isupper) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8534)

  Report if a character is a hexadecimal digit.

  **Result:** non-zero if x falls within the character class, zero otherwise.

  **Call shape [`SDL_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8534):**

  ```lm2
  text\sdl\isxdigit(input_x)
  ```

  <a id="worked-capi_b0462f057799f0c6"></a>
  **LMX example · `SDL_isxdigit`**

  A hexadecimal number contains the letter `F`, ASCII code 70.

  ```lm2
  HexCheck:
      return: int
      run:
          int: ascii 70
          return: text\sdl\isxdigit(ascii)
  ```

  A nonzero answer confirms that the letter is allowed.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only treat ASCII values
  'A' through 'F', 'a' through 'f', and '0' through '9', as true.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-514)

  Source: [SDL_stdinc.h:2258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2258) · [SDL_stdinc.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0462f057799f0c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_isxdigit](https://wiki.libsdl.org/SDL3/SDL_isxdigit) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8342)

  Search a UTF-8 string for the first instance of a specific substring, case-insensitively.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8342):**

  ```lm2
  text\sdl\strcasestr(input_haystack input_needle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will work with Unicode strings, using a technique called
  "case-folding" to handle the vast majority of case-sensitive human
  languages regardless of system locale. It can deal with expanding values: a
  German Eszett character can compare against two ASCII 's' chars and be
  considered a match, for example. A notable exception: it does not handle
  the Turkish 'i' character; human language is complicated!

  Since this handles Unicode, it expects the strings to be well-formed UTF-8
  and not a null-terminated string of arbitrary bytes. Bytes that are not
  valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), which is to say two strings of random bits may turn out to
  match if they convert to the same amount of replacement characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1134)

  Source: [SDL_stdinc.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3336) · [SDL_stdinc.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3d2b4d83ffb1f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strcasestr](https://wiki.libsdl.org/SDL3/SDL_strcasestr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L8541)

  Convert low-ASCII English letters to lowercase.

  **Result:** lowercase version of x, or x if no conversion available.

  **Call shape [`SDL_tolower`](../../docs/core_catalog/bindings/text.lm2#L8541):**

  ```lm2
  text\sdl\tolower(input_x)
  ```

  <a id="worked-capi_fac8fd49f6cb5dbe"></a>
  **LMX example · `SDL_tolower`**

  Convert the letter `A` to lowercase.

  ```lm2
  LowercaseInitial:
      return: int
      run:
          int: ascii 65
          return: text\sdl\tolower(ascii)
  ```

  The result is 97, the ASCII code for `a`.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only convert ASCII
  values 'A' through 'Z' to lowercase.

  This function returns the lowercase equivalent of `x`. If a character
  cannot be converted, or is already lowercase, this function returns `x`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-523)

  Source: [SDL_stdinc.h:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2401) · [SDL_stdinc.h:2417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fac8fd49f6cb5dbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_tolower](https://wiki.libsdl.org/SDL3/SDL_tolower) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L8548)

  Convert low-ASCII English letters to uppercase.

  **Result:** capitalized version of x, or x if no conversion available.

  **Call shape [`SDL_toupper`](../../docs/core_catalog/bindings/text.lm2#L8548):**

  ```lm2
  text\sdl\toupper(input_x)
  ```

  <a id="worked-capi_46fb09b6926885c5"></a>
  **LMX example · `SDL_toupper`**

  Convert the letter `z` to uppercase.

  ```lm2
  UppercaseInitial:
      return: int
      run:
          int: ascii 122
          return: text\sdl\toupper(ascii)
  ```

  The result is 90, the code for `Z`.

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: Regardless of system locale, this will only convert ASCII
  values 'a' through 'z' to uppercase.

  This function returns the uppercase equivalent of `x`. If a character
  cannot be converted, or is already uppercase, this function returns `x`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_stdlib.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-522)

  Source: [SDL_stdinc.h:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2383) · [SDL_stdinc.h:2399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46fb09b6926885c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_toupper](https://wiki.libsdl.org/SDL3/SDL_toupper) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L962)

  Remove all whitespace from a string

  **Result:** A pointer to the destination string's null terminator.

  **Call shape [`apr_collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L962):**

  ```lm2
  text\apr\collapse_spaces(input_dest input_src)
  ```

  **C implementation:** [apr_cpystrn.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-220)

  Source: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac42ff0a28855383).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3795)

  ASCII only

  **Call shape [`gb_str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3795):**

  ```lm2
  text\gb\str_to_lower(input_str)
  ```

  **Implementation in header:** [gb.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6068)

  Source: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ae75548ca9d4ef6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3800)

  **Call shape [`gb_str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3800):**

  ```lm2
  text\gb\str_to_upper(input_str)
  ```

  **Implementation in header:** [gb.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6076)

  Source: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2aa812a11733b99e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3394)

  **Call shape [`gb_string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3394):**

  ```lm2
  text\gb\string_available_space(input_str)
  ```

  **Implementation in header:** [gb.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6583)

  Source: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_78e6105312da72fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_available_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3674)

  **Call shape [`gb_string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3674):**

  ```lm2
  text\gb\string_make_space_for(input_str input_add_len)
  ```

  **Implementation in header:** [gb.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6655)

  Source: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_13fffaa52c3e8748).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_space_for](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1446)

  **Call shape [`lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1446):**

  ```lm2
  text\ea_libc\lmx_ea_isalnum(input_ch)
  ```

  **C implementation:** [isalnum.c:5 (isalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e5bc4b24504078cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1451)

  **Call shape [`lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1451):**

  ```lm2
  text\ea_libc\lmx_ea_isalpha(input_ch)
  ```

  **C implementation:** [isalpha.c:5 (isalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3b4535afa504ce1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1456)

  **Call shape [`lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1456):**

  ```lm2
  text\ea_libc\lmx_ea_isascii(input_ch)
  ```

  **C implementation:** [isascii.c:5 (isascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_cd2e82028847f303).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1461)

  **Call shape [`lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1461):**

  ```lm2
  text\ea_libc\lmx_ea_isblank(input_ch)
  ```

  **C implementation:** [isblank.c:5 (isblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_387a25d37a5c0768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1466)

  **Call shape [`lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1466):**

  ```lm2
  text\ea_libc\lmx_ea_iscntrl(input_ch)
  ```

  **C implementation:** [iscntrl.c:5 (iscntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_68c5efc446c2355c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1471)

  **Call shape [`lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1471):**

  ```lm2
  text\ea_libc\lmx_ea_isdigit(input_ch)
  ```

  **C implementation:** [isdigit.c:5 (isdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_9a2aed75c5c48fc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1476)

  **Call shape [`lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1476):**

  ```lm2
  text\ea_libc\lmx_ea_isgraph(input_ch)
  ```

  **C implementation:** [isgraph.c:5 (isgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_88d2a49b6601dc3d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1481)

  **Call shape [`lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1481):**

  ```lm2
  text\ea_libc\lmx_ea_islower(input_ch)
  ```

  **C implementation:** [islower.c:5 (islower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_dae5ed49158f2718).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1486)

  **Call shape [`lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1486):**

  ```lm2
  text\ea_libc\lmx_ea_isprint(input_ch)
  ```

  **C implementation:** [isprint.c:5 (isprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_444249b92f83877b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1491)

  **Call shape [`lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1491):**

  ```lm2
  text\ea_libc\lmx_ea_ispunct(input_ch)
  ```

  **C implementation:** [ispunct.c:5 (ispunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4837bc69ae28d6db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1496)

  **Call shape [`lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1496):**

  ```lm2
  text\ea_libc\lmx_ea_isspace(input_ch)
  ```

  **C implementation:** [isspace.c:5 (isspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_70b7e7aaec43040c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1501)

  **Call shape [`lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1501):**

  ```lm2
  text\ea_libc\lmx_ea_isupper(input_ch)
  ```

  **C implementation:** [isupper.c:5 (isupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c06fee2119988cf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1506)

  **Call shape [`lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1506):**

  ```lm2
  text\ea_libc\lmx_ea_isxdigit(input_ch)
  ```

  **C implementation:** [isxdigit.c:5 (isxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a0ad1e46f99deb5a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1511)

  **Call shape [`lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1511):**

  ```lm2
  text\ea_libc\lmx_ea_toascii(input_ch)
  ```

  **C implementation:** [toascii.c:5 (toascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_83bf3228014ee731).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1516)

  **Call shape [`lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1516):**

  ```lm2
  text\ea_libc\lmx_ea_tolower(input_ch)
  ```

  **C implementation:** [tolower.c:5 (tolower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_5ade8e04ec5676be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1521)

  **Call shape [`lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1521):**

  ```lm2
  text\ea_libc\lmx_ea_toupper(input_ch)
  ```

  **C implementation:** [toupper.c:5 (toupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=en#line-5)

  Source: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_d2556c868cc855f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3971)

  Retrieve a hash value for the caseless content of the string.

  **Result:** Result of operation, if not ok then value pointed to by `ret` will
  not be valid.

  **Call shape [`lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3971):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
  ```

  **Implementation in header:** [libwapcaplet.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-308)

  Source: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_7995c4ac604c4f7b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_caseless_hash_value](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L4001)

  Optain a lowercased lwc_string from given lwc_string.

  **Result:** Result of operation, if not OK then the value pointed
  to by `ret` will not be valid.

  **Call shape [`lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L4001):**

  ```lm2
  text\libwapcaplet\lwc_string_tolower(input_str input_ret)
  ```

  **C implementation:** [libwapcaplet.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-168)

  Source: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_f0ca87d2c53bdd5c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_tolower](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Strings to compare, a searched character or an accepted/rejected character set. Flags selects matching mode; matchlength receives the matched range length. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8375)

  Compare two null-terminated UTF-8 strings, case-insensitively.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8375):**

  ```lm2
  text\sdl\strcasecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will work with Unicode strings, using a technique called
  "case-folding" to handle the vast majority of case-sensitive human
  languages regardless of system locale. It can deal with expanding values: a
  German Eszett character can compare against two ASCII 's' chars and be
  considered a match, for example. A notable exception: it does not handle
  the Turkish 'i' character; human language is complicated!

  Since this handles Unicode, it expects the string to be well-formed UTF-8
  and not a null-terminated string of arbitrary bytes. Bytes that are not
  valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), which is to say two strings of random bits may turn out to
  match if they convert to the same amount of replacement characters.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1381)

  Source: [SDL_stdinc.h:3886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3886) · [SDL_stdinc.h:3912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3912)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c5412a4a933e780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strcasecmp](https://wiki.libsdl.org/SDL3/SDL_strcasecmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L8618)

  Search a string for the first instance of a specific byte.

  **Result:** a pointer to the first instance of `c` in the string, or NULL if
  not found.

  **Call shape [`SDL_strchr`](../../docs/core_catalog/bindings/text.lm2#L8618):**

  ```lm2
  text\sdl\strchr(input_str input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search ends once it finds the requested byte value, or a null
  terminator byte to end the string.

  Note that this looks for _bytes_, not _characters_, so you cannot match
  against a Unicode codepoint > 255, regardless of character encoding.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1067)

  Source: [SDL_stdinc.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3254) · [SDL_stdinc.h:3272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae8d062bc7667be0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strchr](https://wiki.libsdl.org/SDL3/SDL_strchr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L8384)

  Compare two null-terminated UTF-8 strings.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strcmp`](../../docs/core_catalog/bindings/text.lm2#L8384):**

  ```lm2
  text\sdl\strcmp(input_str1 input_str2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the nature of UTF-8 encoding, this will work with Unicode strings,
  since effectively this function just compares bytes until it hits a
  null-terminating character. Also due to the nature of UTF-8, this can be
  used with SDL_qsort() to put strings in (roughly) alphabetical order.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1342)

  Source: [SDL_stdinc.h:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3836) · [SDL_stdinc.h:3854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3854)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbd3656442acc778).

  **Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strcmp](https://wiki.libsdl.org/SDL3/SDL_strcmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8594)

  Compare two UTF-8 strings, case-insensitively, up to a number of bytes.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8594):**

  ```lm2
  text\sdl\strncasecmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will work with Unicode strings, using a technique called
  "case-folding" to handle the vast majority of case-sensitive human
  languages regardless of system locale. It can deal with expanding values: a
  German Eszett character can compare against two ASCII 's' chars and be
  considered a match, for example. A notable exception: it does not handle
  the Turkish 'i' character; human language is complicated!

  Since this handles Unicode, it expects the string to be well-formed UTF-8
  and not a null-terminated string of arbitrary bytes. Bytes that are not
  valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT
  CHARACTER), which is to say two strings of random bits may turn out to
  match if they convert to the same amount of replacement characters.

  Note that while this function is intended to be used with UTF-8, `maxlen`
  specifies a _byte_ limit! If the limit lands in the middle of a multi-byte
  UTF-8 sequence, it may convert a portion of the final character to one or
  more Unicode character U+FFFD (REPLACEMENT CHARACTER) so as not to overflow
  a buffer.

  `maxlen` specifies a maximum number of bytes to compare; if the strings
  match to this number of bytes (or both have matched to a null-terminator
  character before this number of bytes), they will be considered equal.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1386)

  Source: [SDL_stdinc.h:3915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3915) · [SDL_stdinc.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3952)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_562063819a1d6e7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strncasecmp](https://wiki.libsdl.org/SDL3/SDL_strncasecmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L8604)

  Compare two UTF-8 strings up to a number of bytes.

  **Result:** less than zero if str1 is "less than" str2, greater than zero if
  str1 is "greater than" str2, and zero if the strings match
  exactly.

  **Call shape [`SDL_strncmp`](../../docs/core_catalog/bindings/text.lm2#L8604):**

  ```lm2
  text\sdl\strncmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Due to the nature of UTF-8 encoding, this will work with Unicode strings,
  since effectively this function just compares bytes until it hits a
  null-terminating character. Also due to the nature of UTF-8, this can be
  used with SDL_qsort() to put strings in (roughly) alphabetical order.

  Note that while this function is intended to be used with UTF-8, it is
  doing a bytewise comparison, and `maxlen` specifies a _byte_ limit! If the
  limit lands in the middle of a multi-byte UTF-8 sequence, it will only
  compare a portion of the final character.

  `maxlen` specifies a maximum number of bytes to compare; if the strings
  match to this number of bytes (or both have matched to a null-terminator
  character before this number of bytes), they will be considered equal.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1361)

  Source: [SDL_stdinc.h:3856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3856) · [SDL_stdinc.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3884)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e444bc77700641b0).

  **Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strncmp](https://wiki.libsdl.org/SDL3/SDL_strncmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L8626)

  Search a string for the last instance of a specific byte.

  **Result:** a pointer to the last instance of `c` in the string, or NULL if
  not found.

  **Call shape [`SDL_strrchr`](../../docs/core_catalog/bindings/text.lm2#L8626):**

  ```lm2
  text\sdl\strrchr(input_str input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search must go until it finds a null terminator byte to end the string.

  Note that this looks for _bytes_, not _characters_, so you cannot match
  against a Unicode codepoint > 255, regardless of character encoding.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1087)

  Source: [SDL_stdinc.h:3274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3274) · [SDL_stdinc.h:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37898827164a8027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strrchr](https://wiki.libsdl.org/SDL3/SDL_strrchr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L8350)

  Search a string for the first instance of a specific substring.

  **Result:** a pointer to the first instance of `needle` in the string, or NULL
  if not found.

  **Call shape [`SDL_strstr`](../../docs/core_catalog/bindings/text.lm2#L8350):**

  ```lm2
  text\sdl\strstr(input_haystack input_needle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The search ends once it finds the requested substring, or a null terminator
  byte to end the string.

  Note that this looks for strings of _bytes_, not _characters_, so it's
  legal to search for malformed and incomplete UTF-8 sequences.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1125)

  Source: [SDL_stdinc.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3293) · [SDL_stdinc.h:3311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abe86cc98825c506).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strstr](https://wiki.libsdl.org/SDL3/SDL_strstr) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L227)

  Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

  **Call shape [`apr_cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L227):**

  ```lm2
  text\apr\cstr_casecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns in integer greater than, equal to, or less than 0,
  according to whether `str1` is considered greater than, equal to,
  or less than `str2.`

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-283)

  Source: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_44941b95dfee448e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L300)

  Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

  **Call shape [`apr_cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L300):**

  ```lm2
  text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns in integer greater than, equal to, or less than 0,
  according to whether `str1` is considered greater than, equal to,
  or less than `str2.`

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-300)

  Source: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_25c75f872f774a49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L365)

  Return `TRUE` iff `str` matches any of the elements of `list`, a list of zero or more glob patterns.

  **Call shape [`apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L365):**

  ```lm2
  text\apr\cstr_match_glob_list(input_str input_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: New in 1.6

  </details>

  **C implementation:** [apr_cstr.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-78)

  Source: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62136220c38a4d21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L372)

  Return `TRUE` iff `str` exactly matches any of the elements of `list.`

  **Call shape [`apr_cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L372):**

  ```lm2
  text\apr\cstr_match_list(input_str input_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: New in 1.6

  </details>

  **C implementation:** [apr_cstr.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-94)

  Source: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a7de0f68b5cca661).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L318)

  Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH. Note that there is no such thing as an illegal pattern.

  **Call shape [`apr_fnmatch`](../../docs/core_catalog/bindings/text.lm2#L318):**

  ```lm2
  text\apr\fnmatch(input_pattern input_strings input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  With all flags unset, a pattern is interpreted as such:

  PATTERN: Backslash followed by any character, including another
  backslash.
  MATCHES: That character exactly.

  PATTERN: ?
  MATCHES: Any single character.

  PATTERN: *
  MATCHES: Any sequence of zero or more characters. (Note that multiple
  *s in a row are equivalent to one.)

  PATTERN: Any character other than \?*[ or a \ at the end of the pattern
  MATCHES: That character exactly. (Case sensitive.)

  PATTERN: [ followed by a class description followed by ]
  MATCHES: A single character described by the class description.
  (Never matches, if the class description reaches until the
  end of the string without a ].) If the first character of
  the class description is ^ or !, the sense of the description
  is reversed. The rest of the class description is a list of
  single characters or pairs of characters separated by -. Any
  of those characters can have a backslash in front of them,
  which is ignored; this lets you use the characters ] and -
  in the character class, as well as ^ and ! at the
  beginning.

  The pattern matches a single character if it
  is one of the listed characters or falls into one of the
  listed ranges (inclusive, case sensitive). Ranges with
  the first character larger than the second are legal but
  never match. Edge cases: [] never matches, and [^] and [!]
  always match without consuming a character.

  Note that these patterns attempt to match the entire string, not
  just find a substring matching the pattern.

  </details>

  **C implementation:** [apr_fnmatch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=en#line-194)

  Source: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c503ed2843a35086).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L213)

  Determine if the given pattern is a regular expression.

  **Result:** non-zero if pattern has any glob characters in it

  **Call shape [`apr_fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L213):**

  ```lm2
  text\apr\fnmatch_test(input_pattern)
  ```

  <a id="worked-capi_02268407ea42fabc"></a>
  **LMX example · `apr_fnmatch_test`**

  Compare the result of `fnmatch_test` with a reference value `expected` of the same type.

  ```lm2
  int: observed text\apr\fnmatch_test(pattern)
  int: matches observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [apr_fnmatch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=en#line-405)

  Source: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_02268407ea42fabc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L391)

  Find all files that match a specified pattern in a directory. The returned array may be empty even if APR_SUCCESS was returned.

  **Result:** APR_SUCCESS if no processing errors occurred, APR error
  code otherwise

  **Call shape [`apr_match_glob`](../../docs/core_catalog/bindings/text.lm2#L391):**

  ```lm2
  text\apr\match_glob(input_dir_pattern input_result input_p)
  ```

  **C implementation:** [apr_fnmatch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=en#line-438)

  Source: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1b1e1cff6f6941f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L160)

  Do a natural order comparison of two strings ignoring the case of the strings.

  **Result:** Either <0, 0, or >0.  If the first string is less than the second
  this returns <0, if they are equivalent it returns 0, and if the
  first string is greater than second string it retuns >0.

  **Call shape [`apr_strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L160):**

  ```lm2
  text\apr\strnatcasecmp(input_a input_b)
  ```

  **C implementation:** [apr_strnatcmp.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=en#line-146)

  Source: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_632ed7047bb42203).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L169)

  Do a natural order comparison of two strings.

  **Result:** Either <0, 0, or >0.  If the first string is less than the second
  this returns <0, if they are equivalent it returns 0, and if the
  first string is greater than second string it retuns >0.

  **Call shape [`apr_strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L169):**

  ```lm2
  text\apr\strnatcmp(input_a input_b)
  ```

  **C implementation:** [apr_strnatcmp.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=en#line-139)

  Source: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4e856cdebc56894).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L3254)

  **Call shape [`gb_strcmp`](../../docs/core_catalog/bindings/text.lm2#L3254):**

  ```lm2
  text\gb\strcmp(input_s1 input_s2)
  ```

  **Implementation in header:** [gb.h:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6149)

  Source: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1d5586ee8f9f0df3).

  **Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strcmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3380)

  **Call shape [`gb_string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3380):**

  ```lm2
  text\gb\string_are_equal(input_lhs input_rhs)
  ```

  **Implementation in header:** [gb.h:6691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6691)

  Source: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8697b21451608327).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_are_equal](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L3448)

  **Call shape [`gb_strncmp`](../../docs/core_catalog/bindings/text.lm2#L3448):**

  ```lm2
  text\gb\strncmp(input_s1 input_s2 input_len)
  ```

  **Implementation in header:** [gb.h:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6217)

  Source: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_608a47ff2673f4f5).

  **Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strncmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1560)

  **Call shape [`lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1560):**

  ```lm2
  text\ea_libc\lmx_ea_strchr(input_s input_c)
  ```

  **C implementation:** [strchr.c:7 (strchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3a6fd19398f31ffe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1566)

  **Call shape [`lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1566):**

  ```lm2
  text\ea_libc\lmx_ea_strchrnul(input_s input_c)
  ```

  **C implementation:** [strchrnul.c:13 (__strchrnul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=en#line-13)

  Source: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_0d5d07337858b7a6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1368)

  **Call shape [`lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1368):**

  ```lm2
  text\ea_libc\lmx_ea_strcmp(input_a input_b)
  ```

  **C implementation:** [strcmp.c:12 (strcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=en#line-12)

  Source: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_f16b3223a7de23a8).

  **Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1418)

  **Call shape [`lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1418):**

  ```lm2
  text\ea_libc\lmx_ea_strcspn(input_s input_reject)
  ```

  **C implementation:** [strcspn.c:8 (strcspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=en#line-8)

  Source: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4b4594aaf822e48b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

  <a id="scenario-more_systems_ea_overlap_move"></a>
  **Remove a prefix using overlapping memory ranges**

  Find the colon in “prefix:value” and move the value to the beginning. memmove handles overlapping source and destination ranges.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsEaOverlapMove:
      return: int
      run:
          []char: buffer "prefix:value"
          size_t: prefix text\ea_libc\lmx_ea_strcspn(@buffer[0] ":")
          Standard\assert(prefix = 6)
          size_t: remaining text\ea_libc\lmx_ea_strlen(@buffer[0]) - prefix
          Standard\assert(os\memory\ea_libc\lmx_ea_memmove(@buffer[0] @buffer[prefix + 1] remaining) = @buffer[0])
          Standard\assert(text\ea_libc\lmx_ea_strlen(@buffer[0]) = 5 && Standard\strcmp(@buffer[0] "value") = 0)
          Standard\puts("overlapping move: prefix:value -> value")
          return: 0
  ```

  The result is “value”, five bytes long. Move the terminating zero byte together with the content.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.lm3&lang=en&ref=main#line-1)

- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1535)

  **Call shape [`lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1535):**

  ```lm2
  text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
  ```

  **C implementation:** [strncmp.c:12 (strncmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=en#line-12)

  Source: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_893acb003324ce93).

  **Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1572)

  **Call shape [`lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1572):**

  ```lm2
  text\ea_libc\lmx_ea_strrchr(input_s input_c)
  ```

  **C implementation:** [strrchr.c:7 (strrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_fe23867f572ba5f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1396)

  **Call shape [`lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1396):**

  ```lm2
  text\ea_libc\lmx_ea_strspn(input_s input_accept)
  ```

  **C implementation:** [strspn.c:7 (strspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4727878fa1459595).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1407)

  **Call shape [`lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1407):**

  ```lm2
  text\ea_libc\lmx_ea_strstr(input_s input_needle)
  ```

  **C implementation:** [strstr.c:38 (strstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=en#line-38)

  Source: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_aed8f20708db2b49).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3987)

  Check if two interned strings are case-insensitively equal.

  **Result:** Result of operation, if not ok then value pointed to by `ret` will
  not be valid.

  **Call shape [`lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3987):**

  ```lm2
  text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
  ```

  **Implementation in header:** [libwapcaplet.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=en#line-243)

  Source: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_f546403665630b2b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_string_caseless_isequal](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L9574)

  Compile regex string pattern to a regex_t-array.

  **Call shape [`re_compile`](../../docs/core_catalog/bindings/text.lm2#L9574):**

  ```lm2
  text\tiny_regex_c\re_compile(input_pattern)
  ```

  **C implementation:** [re.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-109)

  Source: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_857e86208a906625).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_compile](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L9589)

  Find matches of the txt pattern inside text (will compile automatically first).

  **Call shape [`re_match`](../../docs/core_catalog/bindings/text.lm2#L9589):**

  ```lm2
  text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public functions:

  </details>

  **C implementation:** [re.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-73)

  Source: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_25f09bf8f4ed9160).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_match](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)

  <a id="scenario-data_regex_extract_price"></a>
  **Extract a price from text**

  The regular expression describes one or more digits, a decimal point and exactly two following digits. Matching returns the starting offset and writes the match length separately.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexExtractPrice:
      return: int
      run:
          []char: pricePattern "[0-9]+\\.[0-9][0-9]\0"
          []char: inputBytes "price: 12.50 EUR\0"
          const_char_ptr: input @inputBytes[0]
          int: length 0
          int: offset text\re_match(@pricePattern[0], input, @length)
          Standard\assert(offset = 7 && length = 5)
          Standard\assert(Standard\memcmp(@inputBytes[offset], "12.50", length) = 0)
          Standard\assert(Standard\memcmp(@inputBytes[offset] "12.50" length) = 0)
          Standard\puts("price: 12.50")
          return: 0
  ```

  In price: 12.50 EUR, the match starts at byte 7 and spans five bytes. Print only the matched slice: price: 12.50.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.lm3&lang=en&ref=main#line-1)

- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9604)

  Find matches of the compiled pattern inside text.

  **Call shape [`re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9604):**

  ```lm2
  text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
  ```

  **C implementation:** [re.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=en#line-78)

  Source: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_c96d28a23380a292).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Repository: tiny_regex_c: re_matchp](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

  <a id="scenario-data_regex_reuse_pattern"></a>
  **Validate several codes with one pattern**

  Compile a pattern for two uppercase letters, a dash and three digits once. Anchor both ends so that an extra suffix also makes a code invalid.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexReusePattern:
      return: int
      run:
          []char: codePattern "^[A-Z][A-Z]-[0-9][0-9][0-9]$\0"
          []char: firstCode "AB-123\0"
          []char: secondCode "ZX-009\0"
          []char: lowercaseCode "ab-123\0"
          []char: extendedCode "AB-123x\0"
          text\tiny_regex_c\re_t: pattern text\re_compile(@codePattern[0])
          int: length 0
          Standard\assert(pattern != 0)
          Standard\assert(text\re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
          Standard\assert(text\re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
          Standard\assert(text\re_matchp(pattern, @lowercaseCode[0], @length) = -1)
          Standard\assert(text\re_matchp(pattern, @extendedCode[0], @length) = -1)
          Standard\puts("codes: 2 accepted, 2 rejected")
          return: 0
  ```

  AB-123 and ZX-009 pass; ab-123 and AB-123x fail. All calls reuse the tiny-regex-c compiled pattern, which requires no separate deallocation.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=en&ref=main#line-1)

<a id="example-capi_25f09bf8f4ed9160"></a>
### LMX example · `re_match`

Find a run of one or more letters a in `caaab`. Supply C strings `a+` and `caaab`, plus space for the match length.

```lm2
FindRun:
    const_char_ptr: pattern
    const_char_ptr: subject
    @int: matchLength
    return: int
    run:
        return: text\tiny_regex_c\re_match(pattern subject matchLength)
```

The function returns offset 1 and stores length 3 in `matchLength`. The matched text is `aaa`.

[`re_match`](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#method-capi_25f09bf8f4ed9160) · [Reference inputs](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L60) · [Call check](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L81)

**Practical examples**

- [Extract a price from text](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#scenario-data_regex_extract_price)
- [Validate several codes with one pattern](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.md#scenario-data_regex_reuse_pattern)

<a id="purpose-editing"></a>
## Copying, joining and editing

Copying and concatenation require sufficient destination capacity. Allocating functions return a new buffer; bounded variants report length or remaining space according to their contract.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Destination and copy/join sources with their lengths. Vec/nvec supplies parts; sep_chars and chop_whitespace controls splitting and trimming. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L8434)

  Allocate a copy of a string.

  **Result:** a pointer to the newly-allocated string.

  **Call shape [`SDL_strdup`](../../docs/core_catalog/bindings/text.lm2#L8434):**

  ```lm2
  text\sdl\strdup(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allocates enough space for a null-terminated copy of `str`, using
  SDL_malloc, and then makes a copy of the string into this space.

  The returned string is owned by the caller, and should be passed to
  SDL_free when no longer needed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1008)

  Source: [SDL_stdinc.h:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3148) · [SDL_stdinc.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61e0d5479bf73690).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strdup](https://wiki.libsdl.org/SDL3/SDL_strdup) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strlcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e)

  Concatenate strings.

  **Result:** the length (in characters, excluding the null terminator) of the
  string in `dst` plus the length of `src`.

  **Call form `SDL_strlcat`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function appends up to `maxlen` - SDL_strlen(dst) - 1 characters from
  `src` to the end of the string in `dst`, then appends a null terminator.

  `src` and `dst` must not overlap.

  If `maxlen` - SDL_strlen(dst) - 1 is less than or equal to 0, then `dst` is
  unmodified.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strlcpy

  </details>

  **C implementation:** [SDL_string.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-994)

  Source: [SDL_stdinc.h:3120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3120) · [SDL_stdinc.h:3146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3146)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strlcat](https://wiki.libsdl.org/SDL3/SDL_strlcat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2)

  Copy a string.

  **Result:** the length (in characters, excluding the null terminator) of
  `src`.

  **Call form `SDL_strlcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function copies up to `maxlen` - 1 characters from `src` to `dst`,
  then appends a null terminator.

  If `maxlen` is 0, no characters are copied and no null terminator is
  written.

  If you want to copy an UTF-8 string but need to ensure that multi-byte
  sequences are not truncated, consider using SDL_utf8strlcpy().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_strlcat
  sa: SDL_utf8strlcpy

  </details>

  **C implementation:** [SDL_string.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-926)

  Source: [SDL_stdinc.h:3063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3063) · [SDL_stdinc.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strlcpy](https://wiki.libsdl.org/SDL3/SDL_strlcpy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L8740)

  Allocate a copy of a string, up to n characters.

  **Result:** a pointer to the newly-allocated string.

  **Call shape [`SDL_strndup`](../../docs/core_catalog/bindings/text.lm2#L8740):**

  ```lm2
  text\sdl\strndup(input_str input_maxlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allocates enough space for a null-terminated copy of `str`, up to
  `maxlen` bytes, using SDL_malloc, and then makes a copy of the string into
  this space.

  If the string is longer than `maxlen` bytes, the returned string will be
  `maxlen` bytes long, plus a null-terminator character that isn't included
  in the count.

  The returned string is owned by the caller, and should be passed to
  SDL_free when no longer needed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1018)

  Source: [SDL_stdinc.h:3166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3166) · [SDL_stdinc.h:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4b97f2346d72da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strndup](https://wiki.libsdl.org/SDL3/SDL_strndup) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L980)

  Copy up to dst_size characters from src to dst; does not copy past a NUL terminator in src, but always terminates dst with a NUL regardless.

  **Result:** Pointer to the NUL terminator of the destination string, dst

  **Call shape [`apr_cpystrn`](../../docs/core_catalog/bindings/text.lm2#L980):**

  ```lm2
  text\apr\cpystrn(input_dst input_src input_dst_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note the differences between this function and strncpy():
  1) strncpy() doesn't always NUL terminate; apr_cpystrn() does.
  2) strncpy() pads the destination string with NULs, which is often
  unnecessary; apr_cpystrn() does not.
  3) strncpy() returns a pointer to the beginning of the dst string;
  apr_cpystrn() returns a pointer to the NUL terminator of dst,
  to allow a check for truncation.

  </details>

  **C implementation:** [apr_cpystrn.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-46)

  Source: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_19c1783d5f276695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L480)

  Like apr_cstr_split(), but append to existing `array` instead of creating a new one. Allocate the copied substrings in `pool` (i.e., caller decides whether or not to pass `array`->pool as `pool`).

  **Call shape [`apr_cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L480):**

  ```lm2
  text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: New in 1.6

  </details>

  **C implementation:** [apr_cstr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-30)

  Source: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fb196e7cfc44af2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L813)

  Duplicate a block of memory.

  **Result:** The new block of memory or NULL if m == NULL

  **Call shape [`apr_pmemdup`](../../docs/core_catalog/bindings/text.lm2#L813):**

  ```lm2
  text\apr\pmemdup(input_p input_m input_n)
  ```

  **C implementation:** [apr_strings.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-112)

  Source: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f54519932b76938a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrcat`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade)

  Concatenate multiple strings, allocating memory out a pool ... The strings to concatenate. The final string must be NULL

  **Result:** The new string

  **Call form `apr_pstrcat`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_strings.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-123)

  Source: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L896)

  Concatenate multiple strings specified in a writev-style vector

  **Result:** The new string

  **Call shape [`apr_pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L896):**

  ```lm2
  text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
  ```

  **C implementation:** [apr_strings.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-177)

  Source: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5d4ac8c23534e143).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L658)

  duplicate a string into memory allocated out of a pool

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrdup`](../../docs/core_catalog/bindings/text.lm2#L658):**

  ```lm2
  text\apr\pstrdup(input_p input_s)
  ```

  **C implementation:** [apr_strings.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-69)

  Source: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_10bbc57a0873c1a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L676)

  Create a null-terminated string by making a copy of a sequence of characters and appending a null byte This is a faster alternative to apr_pstrndup(), for use when you know that the string being duplicated really has 'n' or more characters. If the string might contain fewer characters, use apr_pstrndup().

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L676):**

  ```lm2
  text\apr\pstrmemdup(input_p input_s input_n)
  ```

  **C implementation:** [apr_strings.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-99)

  Source: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70c18b1ef91f5938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L687)

  Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated The amount of memory allocated from the pool is the length of the returned string including the NUL terminator

  **Result:** The new string or NULL if s == NULL

  **Call shape [`apr_pstrndup`](../../docs/core_catalog/bindings/text.lm2#L687):**

  ```lm2
  text\apr\pstrndup(input_p input_s input_n)
  ```

  **C implementation:** [apr_strings.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-82)

  Source: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3fc2951dc009fa86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L3746)

  **Call shape [`gb_str_concat`](../../docs/core_catalog/bindings/text.lm2#L3746):**

  ```lm2
  text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
  ```

  **Implementation in header:** [gb.h:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6284)

  Source: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_767bad30d6031f5e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_concat](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L3686)

  **Call shape [`gb_strcpy`](../../docs/core_catalog/bindings/text.lm2#L3686):**

  ```lm2
  text\gb\strcpy(input_dest input_source)
  ```

  **Implementation in header:** [gb.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6156)

  Source: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a552847d2b016ece).

  **Further reading:** [DevDocs: strcpy (related C operation)](https://devdocs.io/c/string/byte/strcpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3389)

  **Call shape [`gb_string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3389):**

  ```lm2
  text\gb\string_allocation_size(input_str)
  ```

  <a id="worked-capi_7ee94d32bf1689aa"></a>
  **LMX example · `gb_string_allocation_size`**

  Collect the inputs of `string_allocation_size` in one method description.

  ```lm2
  ReadStringAllocationSize:
      text\gb\gbString_const: str
      return: text\gb\isize
      run:
          return: text\gb\string_allocation_size(str)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:6685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6685)

  Source: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7ee94d32bf1689aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_allocation_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L3662)

  **Call shape [`gb_string_append`](../../docs/core_catalog/bindings/text.lm2#L3662):**

  ```lm2
  text\gb\string_append(input_str input_other)
  ```

  **Implementation in header:** [gb.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6594)

  Source: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7e4aad9d53d1a70b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

- [`text\string_append_fmt`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720)

  **Call form `gb_string_append_fmt`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:6625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6625)

  Source: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_fmt](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3650)

  **Call shape [`gb_string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3650):**

  ```lm2
  text\gb\string_append_length(input_str input_other input_num_bytes)
  ```

  **Implementation in header:** [gb.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6596)

  Source: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_606c6d997b2cd81f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3636)

  **Call shape [`gb_string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3636):**

  ```lm2
  text\gb\string_appendc(input_str input_other)
  ```

  **Implementation in header:** [gb.h:6612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6612)

  Source: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1a8916caeac40b05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_appendc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3578)

  **Call shape [`gb_string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3578):**

  ```lm2
  text\gb\string_duplicate(input_a input_str)
  ```

  **Implementation in header:** [gb.h:6578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6578)

  Source: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f0ec5dc28dff3e1d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_duplicate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L3625)

  **Call shape [`gb_string_trim`](../../docs/core_catalog/bindings/text.lm2#L3625):**

  ```lm2
  text\gb\string_trim(input_str input_cut_set)
  ```

  **Implementation in header:** [gb.h:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6709)

  Source: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_12c22550d462ce20).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3345)

  **Call shape [`gb_string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3345):**

  ```lm2
  text\gb\string_trim_space(input_str)
  ```

  **Implementation in header:** [gb.h:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6734)

  Source: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_40565e9e92a13e7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_trim_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3727)

  **Call shape [`gb_strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3727):**

  ```lm2
  text\gb\strlcpy(input_dest input_source input_len)
  ```

  **Implementation in header:** [gb.h:6182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6182)

  Source: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0d1429514e532727).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strlcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L3714)

  **Call shape [`gb_strncpy`](../../docs/core_catalog/bindings/text.lm2#L3714):**

  ```lm2
  text\gb\strncpy(input_dest input_source input_len)
  ```

  **Implementation in header:** [gb.h:6166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6166)

  Source: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6a7064eff66fc27a).

  **Further reading:** [DevDocs: strncpy (related C operation)](https://devdocs.io/c/string/byte/strncpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strncpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1427)

  **Call shape [`lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1427):**

  ```lm2
  text\ea_libc\lmx_ea_strdup(input_s)
  ```

  **C implementation:** [strdup.c:42 (strdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=en#line-42)

  Source: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_4c096699a7ad0c90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1622)

  **Call shape [`lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1622):**

  ```lm2
  text\ea_libc\lmx_ea_strndup(input_s input_n)
  ```

  **C implementation:** [strndup.c:41 (strndup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=en#line-41)

  Source: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_af70e9b7496fadeb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L4019)

  Intern a substring.

  **Result:** Result of operation, if not OK then the value
  pointed to by `ret` will not be valid.

  **Call shape [`lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L4019):**

  ```lm2
  text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Intern a subsequence of the provided ::lwc_string.

  </details>

  **C implementation:** [libwapcaplet.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=en#line-152)

  Source: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.md#method-capi_6572edc5705ca087).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String interning](https://en.wikipedia.org/wiki/String_interning) · [Repository: libwapcaplet: lwc_intern_substring](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `len`, `slen`, `srclen`, `bufsize` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Escaping/parsing output, characters and flags for the selected format. Sep sets the delimiter; token_context/cont retains the position between tokenization calls. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L335)

  Divide `input` into substrings, interpreting any char from `sep` as a token separator.

  **Call shape [`apr_cstr_split`](../../docs/core_catalog/bindings/text.lm2#L335):**

  ```lm2
  text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return an array of copies of those substrings (plain const char*),
  allocating both the array and the copies in `pool.`

  None of the elements added to the array contain any of the
  characters in `sep_chars`, and none of the new elements are empty
  (thus, it is possible that the returned array will have length
  zero).

  If `chop_whitespace` is TRUE, then remove leading and trailing
  whitespace from the returned strings.

  since: New in 1.6

  </details>

  **C implementation:** [apr_cstr.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-67)

  Source: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_da04f6f860128155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L406)

  Get the next token from `*str` interpreting any char from `sep` as a token separator. Separators at the beginning of `str` will be skipped. Returns a pointer to the beginning of the first token in `*str` or NULL if no token is left. Modifies `str` such that the next call will return the next token.

  **Call shape [`apr_cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L406):**

  ```lm2
  text\apr\cstr_tokenize(input_sep input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The content of `*str` may be modified by this function.

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-110)

  Source: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a61220feb4e1dbd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1049)

  Escape control characters in a string, as performed by the shell's 'echo' command. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1049):**

  ```lm2
  text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any non ascii character will be encoded as '\\xHH', where HH is the hex
  code of the character.

  If quote is not zero, the double quote character will also be escaped.

  </details>

  **C implementation:** [apr_escape.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-831)

  Source: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c75ccc117ee11c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1069)

  Apply entity encoding to a string. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1069):**

  ```lm2
  text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If toasc is not zero, any non ascii character will be encoded as
  '%\#ddd;', where ddd is the decimal code of the character.

  </details>

  **C implementation:** [apr_escape.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-526)

  Source: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f75cd60bbac14859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1165)

  Convert binary data to a hex encoding.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

  **Call shape [`apr_escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1165):**

  ```lm2
  text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
  ```

  **C implementation:** [apr_escape.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-980)

  Source: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9feb97c3afad6cd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1185)

  Apply LDAP escaping to binary data. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

  **Call shape [`apr_escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1185):**

  ```lm2
  text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
  ```

  **C implementation:** [apr_escape.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-1144)

  Source: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ce0dbe7f794cfc9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L1028)

  Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808. In all cases if a ':' occurs before the first '/' in the URL, the URL should be prefixed with "./" (or the ':' escaped). In the case of Unix, this means leaving '/' alone, but otherwise doing what escape_path_segment() does. For efficiency reasons, we don't use escape_path_segment(), which is provided for reference. Again, RFC 1808 is where this stuff is defined.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or if the string was NULL

  **Call shape [`apr_escape_path`](../../docs/core_catalog/bindings/text.lm2#L1028):**

  ```lm2
  text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If partial is set, os_escape_path() assumes that the path will be appended to
  something with a '/' in it (and thus does not prefix "./").

  </details>

  **C implementation:** [apr_escape.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-369)

  Source: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1776000e12102593).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1087)

  Escape a path segment, as defined in RFC1808.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1087):**

  ```lm2
  text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
  ```

  **C implementation:** [apr_escape.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-301)

  Source: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_72e952d197f1cf64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1097)

  Perform shell escaping on the provided string.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1097):**

  ```lm2
  text\apr\escape_shell(input_escaped input_str input_slen input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Shell escaping causes characters to be prefixed with a '\' character.

  </details>

  **C implementation:** [apr_escape.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-41)

  Source: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0460221c9d7632a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1107)

  Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or if the stirng was NULL

  **Call shape [`apr_escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1107):**

  ```lm2
  text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
  ```

  **C implementation:** [apr_escape.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-452)

  Source: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bab85f5ed6b14f12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L501)

  Parse the options initialized by apr_getopt_init().

  **Result:** There are four potential status values on exit. They are:

  APR_EOF      --  No more options to parse
  APR_BADCH    --  Found a bad option character
  APR_BADARG   --  No argument followed the option flag
  APR_SUCCESS  --  The next option was found.

  **Call shape [`apr_getopt`](../../docs/core_catalog/bindings/text.lm2#L501):**

  ```lm2
  text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
  ```

  **C implementation:** [getopt.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=en#line-71)

  Source: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cb3298ea05feb940).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1217)

  Initialize the arguments for parsing by apr_getopt(). Arguments 3 and 4 are most commonly argc and argv from main(argc, argv) The (*os)->errfn is initialized to fprintf(stderr... but may be overridden.

  **Call shape [`apr_getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1217):**

  ```lm2
  text\apr\getopt_init(input_os input_cont input_argc input_argv)
  ```

  **C implementation:** [getopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=en#line-40)

  Source: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2d9d7b53a30c3592).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L528)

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

  **Call shape [`apr_getopt_long`](../../docs/core_catalog/bindings/text.lm2#L528):**

  ```lm2
  text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
  ```

  **C implementation:** [getopt.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=en#line-200)

  Source: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0c1366c721fc4af2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L352)

  Display a prompt and read in the password from stdin. If the password entered must be truncated to fit in the provided buffer, APR_ENAMETOOLONG will be returned. Note that the bufsize paramater is passed by reference for no reason; its value will never be modified by the apr_password_get() function.

  **Call shape [`apr_password_get`](../../docs/core_catalog/bindings/text.lm2#L352):**

  ```lm2
  text\apr\password_get(input_prompt input_pwbuf input_bufsize)
  ```

  **C implementation:** [apr_getpass.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpasswd%2Fapr_getpass.c&lang=en#line-232)

  Source: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08b2fd8c4cf62db8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L744)

  Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L744):**

  ```lm2
  text\apr\pescape_echo(input_p input_str input_quote)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any non ascii character will be encoded as '\\xHH', where HH is the hex
  code of the character.

  If quote is not zero, the double quote character will also be escaped.

  </details>

  **C implementation:** [apr_escape.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-961)

  Source: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_439c88530ec57253).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L762)

  Apply entity encoding to a string, returning the result from a pool. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L762):**

  ```lm2
  text\apr\pescape_entity(input_p input_str input_toasc)
  ```

  **C implementation:** [apr_escape.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-638)

  Source: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef04623a076492de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L831)

  Convert binary data to a hex encoding, and return the results from a pool.

  **Result:** A zero padded buffer allocated from the pool on success, or
  NULL if src was NULL.

  **Call shape [`apr_pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L831):**

  ```lm2
  text\apr\pescape_hex(input_p input_src input_slen input_colon)
  ```

  **C implementation:** [apr_escape.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-1013)

  Source: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8026b71bc847ee57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L850)

  Apply LDAP escaping to binary data, and return the results from a pool. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

  **Result:** A zero padded buffer allocated from the pool on success, or
  NULL if src was NULL.

  **Call shape [`apr_pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L850):**

  ```lm2
  text\apr\pescape_ldap(input_p input_src input_slen input_flags)
  ```

  **C implementation:** [apr_escape.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-1195)

  Source: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_98649d336583e089).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L726)

  Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or if the string was NULL.

  **Call shape [`apr_pescape_path`](../../docs/core_catalog/bindings/text.lm2#L726):**

  ```lm2
  text\apr\pescape_path(input_p input_str input_partial)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In all cases if a ':' occurs before the first '/' in the URL, the URL should
  be prefixed with "./" (or the ':' escaped). In the case of Unix, this means
  leaving '/' alone, but otherwise doing what escape_path_segment() does. For
  efficiency reasons, we don't use escape_path_segment(), which is provided for
  reference. Again, RFC 1808 is where this stuff is defined.

  If partial is set, os_escape_path() assumes that the path will be appended to
  something with a '/' in it (and thus does not prefix "./").

  </details>

  **C implementation:** [apr_escape.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-433)

  Source: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67f6e595732efb9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L614)

  Escape a path segment, as defined in RFC1808, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L614):**

  ```lm2
  text\apr\pescape_path_segment(input_p input_str)
  ```

  **C implementation:** [apr_escape.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-350)

  Source: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5ec4c2fc29c4905b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L623)

  Perform shell escaping on the provided string, returning the result from the pool.

  **Result:** the encoded string, allocated from the pool, or the original
  string if no escaping took place or the string was NULL.

  **Call shape [`apr_pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L623):**

  ```lm2
  text\apr\pescape_shell(input_p input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Shell escaping causes characters to be prefixed with a '\' character.

  If no characters were escaped, the original string is returned.

  </details>

  **C implementation:** [apr_escape.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-100)

  Source: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e3f5be933867d5a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L633)

  Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or if the string was NULL.

  **Call shape [`apr_pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L633):**

  ```lm2
  text\apr\pescape_urlencoded(input_p input_str)
  ```

  <a id="worked-capi_2f4f6874bb5ca484"></a>
  **LMX example · `apr_pescape_urlencoded`**

  Save the address returned by `pescape_urlencoded` and check it before accessing the data.

  ```lm2
  const_char_ptr: address text\apr\pescape_urlencoded(p str)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [apr_escape.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-508)

  Source: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f4f6874bb5ca484).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L645)

  Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are encoded or the string is NULL.

  **Call shape [`apr_punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L645):**

  ```lm2
  text\apr\punescape_entity(input_p input_str)
  ```

  **C implementation:** [apr_escape.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-813)

  Source: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dfd8f651bff7f9bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L781)

  Convert hex encoding to binary data, and return the results from a pool. If the colon character appears between pairs of hex digits, it will be ignored.

  **Result:** A buffer allocated from the pool on success, or NULL if src was
  NULL, or a bad character was present.

  **Call shape [`apr_punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L781):**

  ```lm2
  text\apr\punescape_hex(input_p input_str input_colon input_len)
  ```

  **C implementation:** [apr_escape.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-1124)

  Source: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4b6935b0cc14a460).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L709)

  Unescapes a URL, leaving reserved characters intact, returning the result from a pool.

  **Result:** A string allocated from the pool on success, the original string
  if no characters are decoded, or NULL if a bad escape sequence is found
  or if a character on the forbid list is found, or if the original string
  was NULL.

  **Call shape [`apr_punescape_url`](../../docs/core_catalog/bindings/text.lm2#L709):**

  ```lm2
  text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
  ```

  **C implementation:** [apr_escape.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-252)

  Source: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8911c3512dc69be3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L441)

  Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer

  **Call shape [`apr_tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L441):**

  ```lm2
  text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
  ```

  **C implementation:** [apr_cpystrn.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=en#line-87)

  Source: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3ee8a3f6ef50feaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1127)

  Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
  detected or the string was NULL

  **Call shape [`apr_unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1127):**

  ```lm2
  text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
  ```

  **C implementation:** [apr_escape.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-660)

  Source: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a15ab67580cd2856).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L461)

  Convert hex encoded string to binary data.

  **Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL, or APR_BADCH
  if a non hex character is present.

  **Call shape [`apr_unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L461):**

  ```lm2
  text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
  ```

  **C implementation:** [apr_escape.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-1032)

  Source: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_322dab08ab10f540).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L1005)

  Unescapes a URL, leaving reserved characters intact.

  **Result:** APR_SUCCESS on success, APR_NOTFOUND if no characters are
  decoded or the string is NULL, APR_EINVAL if a bad escape sequence is
  found, APR_BADCH if a character on the forbid list is found.

  **Call shape [`apr_unescape_url`](../../docs/core_catalog/bindings/text.lm2#L1005):**

  ```lm2
  text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
  ```

  **C implementation:** [apr_escape.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=en#line-139)

  Source: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9a334432cc364e84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `text`, `src` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Numeric base, end-of-parse output and permitted bounds. Delim/saveptr/state services separate incremental tokenization operations. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L8412)

  Parse a `double` from a string.

  **Result:** the parsed `double`.

  **Call shape [`SDL_atof`](../../docs/core_catalog/bindings/text.lm2#L8412):**

  ```lm2
  text\sdl\atof(input_str)
  ```

  <a id="worked-capi_0777016e825c90a8"></a>
  **LMX example · `SDL_atof`**

  The C string weight holds 2.75 kilograms. Convert it to grams.

  ```lm2
  double: kilos text\sdl\atof(weight)
  double: grams kilos * 1000.0
  ```

  The result is 2750 grams. The input uses a decimal point.

  <details>
  <summary>Details from the library documentation</summary>

  The result of calling `SDL_atof(str)` is equivalent to `SDL_strtod(str,
  NULL)`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_strtol
  sa: SDL_strtoul
  sa: SDL_strtoll
  sa: SDL_strtoull
  sa: SDL_strtod

  </details>

  **C implementation:** [SDL_string.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1263)

  Source: [SDL_stdinc.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3648) · [SDL_stdinc.h:3668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0777016e825c90a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atof](https://wiki.libsdl.org/SDL3/SDL_atof) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L8423)

  Parse an `int` from a string.

  **Result:** the parsed `int`.

  **Call shape [`SDL_atoi`](../../docs/core_catalog/bindings/text.lm2#L8423):**

  ```lm2
  text\sdl\atoi(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The result of calling `SDL_atoi(str)` is equivalent to
  `(int)SDL_strtol(str, NULL, 10)`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atof
  sa: SDL_strtol
  sa: SDL_strtoul
  sa: SDL_strtoll
  sa: SDL_strtoull
  sa: SDL_strtod
  sa: SDL_itoa

  </details>

  **C implementation:** [SDL_string.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1254)

  Source: [SDL_stdinc.h:3625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3625) · [SDL_stdinc.h:3646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7407eab5e5593636).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_atoi](https://wiki.libsdl.org/SDL3/SDL_atoi) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sscanf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f)

  This works exactly like sscanf() but doesn't require access to a C runtime.

  **Result:** the number of items that matched the format string.

  **Call form `SDL_sscanf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Scan a string, matching a format string, converting each '%' item and
  storing it to pointers provided through variable arguments.

  ... a list of pointers to values to be filled in with scanned items.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1393)

  Source: [SDL_stdinc.h:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4092) · [SDL_stdinc.h:4107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_sscanf](https://wiki.libsdl.org/SDL3/SDL_sscanf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L8657)

  Parse a `double` from a string.

  **Result:** the parsed `double`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtod`](../../docs/core_catalog/bindings/text.lm2#L8657):**

  ```lm2
  text\sdl\strtod(input_str input_endp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function makes fewer guarantees than the C runtime `strtod`:

  - Only decimal notation is guaranteed to be supported. The handling of
  scientific and hexadecimal notation is unspecified.
  - Whether or not INF and NAN can be parsed is unspecified.
  - The precision of the result is unspecified.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_atof
  sa: SDL_strtol
  sa: SDL_strtoll
  sa: SDL_strtoul
  sa: SDL_strtoull

  </details>

  **C implementation:** [SDL_string.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1328)

  Source: [SDL_stdinc.h:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3807) · [SDL_stdinc.h:3834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afbb07ff70dd9296).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtod](https://wiki.libsdl.org/SDL3/SDL_strtod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8817)

  This works exactly like strtok_r() but doesn't require access to a C runtime.

  **Result:** A pointer to the next token, or NULL if no tokens remain.

  **Call shape [`SDL_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8817):**

  ```lm2
  text\sdl\strtok_r(input_str input_delim input_saveptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Break a string up into a series of tokens.

  To start tokenizing a new string, `str` should be the non-NULL address of
  the string to start tokenizing. Future calls to get the next token from the
  same string should specify a NULL.

  Note that this function will overwrite pieces of `str` with null chars to
  split it into tokens. This function cannot be used with const/read-only
  strings!

  `saveptr` just needs to point to a `char *` that can be overwritten; SDL
  will use this to save tokenizing state between calls. It is initialized if
  `str` is non-NULL, and used to resume tokenizing when `str` is NULL.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_strtokr.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_strtokr.c&lang=en#line-24)

  Source: [SDL_stdinc.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3364) · [SDL_stdinc.h:3391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbc7a0273498042f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtok_r](https://wiki.libsdl.org/SDL3/SDL_strtok_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L8675)

  Parse a `long` from a string.

  **Result:** the parsed `long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtol`](../../docs/core_catalog/bindings/text.lm2#L8675):**

  ```lm2
  text\sdl\strtol(input_str input_endp input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `str` starts with whitespace, then those whitespace characters are
  skipped before attempting to parse the number.

  If the parsed number does not fit inside a `long`, the result is clamped to
  the minimum and maximum representable `long` values.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_atof
  sa: SDL_strtoul
  sa: SDL_strtoll
  sa: SDL_strtoull
  sa: SDL_strtod
  sa: SDL_ltoa
  sa: SDL_wcstol

  </details>

  **C implementation:** [SDL_string.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1272)

  Source: [SDL_stdinc.h:3670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3670) · [SDL_stdinc.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a73dd07805b93c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtol](https://wiki.libsdl.org/SDL3/SDL_strtol) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L8692)

  Parse a `long long` from a string.

  **Result:** the parsed `long long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtoll`](../../docs/core_catalog/bindings/text.lm2#L8692):**

  ```lm2
  text\sdl\strtoll(input_str input_endp input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `str` starts with whitespace, then those whitespace characters are
  skipped before attempting to parse the number.

  If the parsed number does not fit inside a `long long`, the result is
  clamped to the minimum and maximum representable `long long` values.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_atof
  sa: SDL_strtol
  sa: SDL_strtoul
  sa: SDL_strtoull
  sa: SDL_strtod
  sa: SDL_lltoa

  </details>

  **C implementation:** [SDL_string.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1300)

  Source: [SDL_stdinc.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3739) · [SDL_stdinc.h:3770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3770)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c20edce08038cb6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtoll](https://wiki.libsdl.org/SDL3/SDL_strtoll) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L8709)

  Parse an `unsigned long` from a string.

  **Result:** the parsed `unsigned long`, or 0 if no number could be parsed.

  **Call shape [`SDL_strtoul`](../../docs/core_catalog/bindings/text.lm2#L8709):**

  ```lm2
  text\sdl\strtoul(input_str input_endp input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `str` starts with whitespace, then those whitespace characters are
  skipped before attempting to parse the number.

  If the parsed number does not fit inside an `unsigned long`, the result is
  clamped to the maximum representable `unsigned long` value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_atof
  sa: SDL_strtol
  sa: SDL_strtoll
  sa: SDL_strtoull
  sa: SDL_strtod
  sa: SDL_ultoa

  </details>

  **C implementation:** [SDL_string.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1286)

  Source: [SDL_stdinc.h:3704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3704) · [SDL_stdinc.h:3735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3735)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_302ef9ea76893ffa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtoul](https://wiki.libsdl.org/SDL3/SDL_strtoul) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L8726)

  Parse an `unsigned long long` from a string.

  **Result:** the parsed `unsigned long long`, or 0 if no number could be
  parsed.

  **Call shape [`SDL_strtoull`](../../docs/core_catalog/bindings/text.lm2#L8726):**

  ```lm2
  text\sdl\strtoull(input_str input_endp input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `str` starts with whitespace, then those whitespace characters are
  skipped before attempting to parse the number.

  If the parsed number does not fit inside an `unsigned long long`, the
  result is clamped to the maximum representable `unsigned long long` value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_atoi
  sa: SDL_atof
  sa: SDL_strtol
  sa: SDL_strtoll
  sa: SDL_strtoul
  sa: SDL_strtod
  sa: SDL_ulltoa

  </details>

  **C implementation:** [SDL_string.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1314)

  Source: [SDL_stdinc.h:3772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3772) · [SDL_stdinc.h:3804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bfa45d3c0e5a30c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_strtoull](https://wiki.libsdl.org/SDL3/SDL_strtoull) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8642)

  This works exactly like vsscanf() but doesn't require access to a C runtime.

  **Result:** the number of items that matched the format string.

  **Call shape [`SDL_vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8642):**

  ```lm2
  text\sdl\vsscanf(input_text input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions identically to SDL_sscanf(), except it takes a `va_list` instead
  of using `...` variable arguments.

  NOLINTNEXTLINE(readability-non-const-parameter)

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_string.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1404) · [SDL_string.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1443)

  Source: [SDL_string.c:1442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L1442) · [SDL_stdinc.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7b793038ed1152f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_vsscanf](https://wiki.libsdl.org/SDL3/SDL_vsscanf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L180)

  parse a base-10 numeric string into a 64-bit numeric value. Equivalent to apr_strtoi64(buf, (char**)NULL, 10).

  **Result:** The numeric value of the string.  On overflow, errno is set
  to ERANGE.  On success, errno is set to 0.

  **Call shape [`apr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L180):**

  ```lm2
  text\apr\atoi64(input_buf)
  ```

  **C implementation:** [apr_strings.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-355)

  Source: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1816d53010ddb39e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1199)

  Parse the C string `str` into a 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1199):**

  ```lm2
  text\apr\cstr_atoi(input_n input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The behaviour otherwise is as described for apr_cstr_strtoi64().

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-379)

  Source: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_34cd3dcb19149a75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L542)

  Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

  **Call shape [`apr_cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L542):**

  ```lm2
  text\apr\cstr_atoi64(input_n input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The behaviour otherwise is as described for apr_cstr_strtoi64().

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-374)

  Source: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cfe5c5a79504024b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L563)

  Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

  **Call shape [`apr_cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L563):**

  ```lm2
  text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Leading whitespace in `str` is skipped in a locale-dependent way.
  After that, the string may contain an optional '+' (positive, default)
  or '-' (negative) character, followed by an optional '0x' prefix if
  base is 0 or 16, followed by numeric digits appropriate for the base.
  If there are any more characters after the numeric digits, an error is
  returned.

  If `base` is zero, then a leading '0x' or '0X' prefix means hexadecimal,
  else a leading '0' means octal (implemented, though not documented, in
  apr_strtoi64() in APR 0.9.0 through 1.5.0), else use base ten.

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-354)

  Source: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_67a569395887c8c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L931)

  Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

  **Call shape [`apr_cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L931):**

  ```lm2
  text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Leading whitespace in `str` is skipped in a locale-dependent way.
  After that, the string may contain an optional '+' (positive, default)
  or '-' (negative) character, followed by an optional '0x' prefix if
  base is 0 or 16, followed by numeric digits appropriate for the base.
  If there are any more characters after the numeric digits, an error is
  returned.

  If `base` is zero, then a leading '0x' or '0X' prefix means hexadecimal,
  else a leading '0' means octal (as implemented, though not documented, in
  apr_strtoi64(), else use base ten.

  warning: The implementation returns APR_ERANGE if the parsed number
  is greater than APR_INT64_MAX, even if it is not greater than `maxval.`

  since: New in 1.6.

  </details>

  **C implementation:** [apr_cstr.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=en#line-318)

  Source: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_edd19154dbe31d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L585)

  Convert a numeric string into an apr_off_t numeric value. *end breaks type safety; where *buf is const, *end needs to be declared as const in APR 2.0

  **Call shape [`apr_strtoff`](../../docs/core_catalog/bindings/text.lm2#L585):**

  ```lm2
  text\apr\strtoff(input_offset input_buf input_end input_base)
  ```

  **C implementation:** [apr_strings.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-236)

  Source: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dd159736f622e34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L426)

  parse a numeric string into a 64-bit numeric value

  **Result:** The numeric value of the string.  On overflow, errno is set
  to ERANGE.  On success, errno is set to 0.

  **Call shape [`apr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L426):**

  ```lm2
  text\apr\strtoi64(input_buf input_end input_base)
  ```

  **C implementation:** [apr_strings.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-244)

  Source: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_512a8872340ea112).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L1145)

  Split a string into separate null-terminated tokens. The tokens are delimited in the string by one or more characters from the sep argument.

  **Result:** The next token from the string

  **Call shape [`apr_strtok`](../../docs/core_catalog/bindings/text.lm2#L1145):**

  ```lm2
  text\apr\strtok(input_str input_sep input_last)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: the 'last' state points to the trailing NUL char of the final
  token, otherwise it points to the character following the current
  token (all successive or empty occurances of sep are skiped on the
  subsequent call to apr_strtok).  Therefore it is possible to avoid
  a strlen() determination, with the following logic;
  toklen = last - retval; if (*last) --toklen;

  </details>

  **C implementation:** [apr_strtok.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strtok.c&lang=en#line-27)

  Source: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d47d5b4be968b85e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3700)

  **Call shape [`gb_strtok`](../../docs/core_catalog/bindings/text.lm2#L3700):**

  ```lm2
  text\gb\strtok(input_output input_src input_delimit)
  ```

  **Implementation in header:** [gb.h:6230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6230)

  Source: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_03c141618fd14d3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strtok](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1634)

  **Call shape [`lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1634):**

  ```lm2
  text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
  ```

  **C implementation:** [strtok.c:103 (strtok)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-103)

  Source: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c386dfe19cc64895).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1648)

  **Call shape [`lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1648):**

  ```lm2
  text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
  ```

  **C implementation:** [strtok.c:43 (__strtok_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-43)

  Source: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_c9c6d0a2e021197d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1586)

  **Call shape [`lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1586):**

  ```lm2
  text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
  ```

  **C implementation:** [strtoll.c:43 (strtoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=en#line-43)

  Source: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_200a47fe616baea8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1599)

  **Call shape [`lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1599):**

  ```lm2
  text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
  ```

  **C implementation:** [strtoull.c:44 (strtoull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=en#line-44)

  Source: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_6d1f6cefc50d5e7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

### Shortest and precise decimal forms

| Arguments | Meaning and use |
| --- | --- |
| `result`, `d`, `f`, `precision` | The floating-point number and Ryū output buffer. Precision sets decimal digits for fixed/exp variants; shortest variants choose the representation automatically. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L8178)

  **Call shape [`d2exp`](../../docs/core_catalog/bindings/text.lm2#L8178):**

  ```lm2
  text\ryu\d2exp(input_d input_precision)
  ```

  **C implementation:** [d2fixed.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-814)

  Source: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_11025e2f6345f24a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8217)

  **Call shape [`d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8217):**

  ```lm2
  text\ryu\d2exp_buffered(input_d input_precision input_result)
  ```

  **C implementation:** [d2fixed.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-809)

  Source: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_77ce8f061c5aaffe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8198)

  **Call shape [`d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8198):**

  ```lm2
  text\ryu\d2exp_buffered_n(input_d input_precision input_result)
  ```

  **C implementation:** [d2fixed.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-566)

  Source: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_cdbcbe22a8a84fae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2exp_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L8184)

  **Call shape [`d2fixed`](../../docs/core_catalog/bindings/text.lm2#L8184):**

  ```lm2
  text\ryu\d2fixed(input_d input_precision)
  ```

  **C implementation:** [d2fixed.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-557)

  Source: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_b5fb26a82ffe72f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8224)

  **Call shape [`d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8224):**

  ```lm2
  text\ryu\d2fixed_buffered(input_d input_precision input_result)
  ```

  **C implementation:** [d2fixed.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-552)

  Source: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_72fc51554d93895d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8205)

  **Call shape [`d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8205):**

  ```lm2
  text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
  ```

  **C implementation:** [d2fixed.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-358)

  Source: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_186a896bcd88ac05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2fixed_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

  <a id="scenario-more_data_ryu_decimal"></a>
  **Format a decimal price and a small number**

  Format a price with two decimal places and a small number in a short representation. The buffered_n variants return the byte count without a terminating zero.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  RyuDecimal:
      return: int
      run:
          [32]char: price
          [32]char: small
          int: priceLength text\d2fixed_buffered_n(12.5, 2, @price[0])
          int: smallLength text\d2s_buffered_n(0.000000125, @small[0])
          Standard\assert(priceLength > 0 && priceLength < 32)
          Standard\assert(smallLength > 0 && smallLength < 32)
          price[priceLength] := 0
          small[smallLength] := 0
          Standard\assert(Standard\strcmp(@price[0], "12.50") = 0)
          Standard\assert(Standard\strcmp(@small[0], "1.25E-7") = 0)
          Standard\puts("price 12.50; small 1.25E-7")
          return: 0
  ```

  Add a zero in each buffer’s remaining space and verify 12.50 and 1.25E-7. Fixed precision suits a price display, while the short representation preserves the numeric value.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.lm3&lang=en&ref=main#line-1)

- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L8134)

  **Call shape [`d2s`](../../docs/core_catalog/bindings/text.lm2#L8134):**

  ```lm2
  text\ryu\d2s(input_f)
  ```

  <a id="worked-capi_fd0a3185c5797f11"></a>
  **LMX example · `d2s`**

  Save the address returned by `d2s` and check it before accessing the data.

  ```lm2
  @char: address text\ryu\d2s(f)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [d2s.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-505)

  Source: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_fd0a3185c5797f11).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8166)

  **Call shape [`d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8166):**

  ```lm2
  text\ryu\d2s_buffered(input_f input_result)
  ```

  **C implementation:** [d2s.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-498)

  Source: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_ff5cc0f5708b61df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8156)

  **Call shape [`d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8156):**

  ```lm2
  text\ryu\d2s_buffered_n(input_f input_result)
  ```

  **C implementation:** [d2s.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-454)

  Source: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_03546f11cfae0158).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: d2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L8144)

  **Call shape [`f2s`](../../docs/core_catalog/bindings/text.lm2#L8144):**

  ```lm2
  text\ryu\f2s(input_f)
  ```

  **C implementation:** [f2s.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-341)

  Source: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_21c07d03e1e746aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8246)

  **Call shape [`f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8246):**

  ```lm2
  text\ryu\f2s_buffered(input_f input_result)
  ```

  **C implementation:** [f2s.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-334)

  Source: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_8caf7ed9e43a3908).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8236)

  **Call shape [`f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8236):**

  ```lm2
  text\ryu\f2s_buffered_n(input_f input_result)
  ```

  **C implementation:** [f2s.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-308)

  Source: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_f03718d55ca214de).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Repository: ryu: f2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

<a id="example-capi_03546f11cfae0158"></a>
#### LMX example · `d2s_buffered_n`

Write the number 1 in scientific notation. Supply a writable `buffer` of at least 25 bytes.

```lm2
ScientificText:
    @char: buffer
    return: int
    run:
        double: value 1.0
        return: text\ryu\d2s_buffered_n(value buffer)
```

The first three bytes contain `1E0`. The function returns length 3 and omits the terminating zero.

[`d2s_buffered_n`](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#method-capi_03546f11cfae0158) · [Reference inputs](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L56) · [Call check](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L76)

**Practical examples**

- [Format a decimal price and a small number](../../docs/core_catalog/bindings/help/core_helpers_ryu.md#scenario-more_data_ryu_decimal)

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

  <details>
  <summary>Details from the library documentation</summary>

  Functions identically to SDL_snprintf(), except it allocates a buffer large
  enough to hold the output string on behalf of the caller.

  On success, this function returns the number of bytes (not characters)
  comprising the output string, not counting the null-terminator character,
  and sets `*strp` to the newly-allocated string.

  On error, this function returns a negative number, and the value of `*strp`
  is undefined.

  The returned string is owned by the caller, and should be passed to
  SDL_free when no longer needed.

  ... a list of values to be used with the format string.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-2422)

  Source: [SDL_stdinc.h:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4236) · [SDL_stdinc.h:4263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4263)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ce7cb7384a3cb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_asprintf](https://wiki.libsdl.org/SDL3/SDL_asprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L8769)

  Convert an integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_itoa`](../../docs/core_catalog/bindings/text.lm2#L8769):**

  ```lm2
  text\sdl\itoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget possible negative
  signs, null terminator bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_uitoa
  sa: SDL_ltoa
  sa: SDL_lltoa

  </details>

  **C implementation:** [SDL_string.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1161)

  Source: [SDL_stdinc.h:3454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3454) · [SDL_stdinc.h:3480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f0bee43c199ca5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_itoa](https://wiki.libsdl.org/SDL3/SDL_itoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L8801)

  Convert a long long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_lltoa`](../../docs/core_catalog/bindings/text.lm2#L8801):**

  ```lm2
  text\sdl\lltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget possible negative
  signs, null terminator bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ulltoa
  sa: SDL_itoa
  sa: SDL_ltoa

  </details>

  **C implementation:** [SDL_string.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1212)

  Source: [SDL_stdinc.h:3568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3568) · [SDL_stdinc.h:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94acb0d997a0e048).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_lltoa](https://wiki.libsdl.org/SDL3/SDL_lltoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L8785)

  Convert a long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ltoa`](../../docs/core_catalog/bindings/text.lm2#L8785):**

  ```lm2
  text\sdl\ltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget possible negative
  signs, null terminator bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ultoa
  sa: SDL_itoa
  sa: SDL_lltoa

  </details>

  **C implementation:** [SDL_string.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1170)

  Source: [SDL_stdinc.h:3510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3510) · [SDL_stdinc.h:3536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87ab87e440bb8324).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ltoa](https://wiki.libsdl.org/SDL3/SDL_ltoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d)

  This works exactly like snprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes that should be written, not counting the
  null-terminator char, or a negative value on error.

  **Call form `SDL_snprintf`:** variadic arguments require a finite typed specialization; source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  Format a string of up to `maxlen`-1 bytes, converting each '%' item with
  values provided through variable arguments.

  While some C runtimes differ on how to deal with too-large strings, this
  function null-terminates the output, by treating the null-terminator as
  part of the `maxlen` count. Note that if `maxlen` is zero, however, no
  bytes will be written at all.

  This function returns the number of _bytes_ (not _characters_) that should
  be written, excluding the null-terminator character. If this returns a
  number >= `maxlen`, it means the output string was truncated. A negative
  return value means an error occurred.

  Referencing the output string's pointer with a format item is undefined
  behavior.

  ... a list of values to be used with the format string.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1805)

  Source: [SDL_stdinc.h:4128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4128) · [SDL_stdinc.h:4159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_snprintf](https://wiki.libsdl.org/SDL3/SDL_snprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\swprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683)

  This works exactly like swprintf() but doesn't require access to a C runtime.

  **Result:** the number of wide characters that should be written, not counting
  the null-terminator char, or a negative value on error.

  **Call form `SDL_swprintf`:** variadic arguments require a finite typed specialization; source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  Format a wide string of up to `maxlen`-1 wchar_t values, converting each
  '%' item with values provided through variable arguments.

  While some C runtimes differ on how to deal with too-large strings, this
  function null-terminates the output, by treating the null-terminator as
  part of the `maxlen` count. Note that if `maxlen` is zero, however, no wide
  characters will be written at all.

  This function returns the number of _wide characters_ (not _codepoints_)
  that should be written, excluding the null-terminator character. If this
  returns a number >= `maxlen`, it means the output string was truncated. A
  negative return value means an error occurred.

  Referencing the output string's pointer with a format item is undefined
  behavior.

  ... a list of values to be used with the format string.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1817)

  Source: [SDL_stdinc.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4161) · [SDL_stdinc.h:4193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_swprintf](https://wiki.libsdl.org/SDL3/SDL_swprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L8850)

  Convert an unsigned integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_uitoa`](../../docs/core_catalog/bindings/text.lm2#L8850):**

  ```lm2
  text\sdl\uitoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget null terminator
  bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_itoa
  sa: SDL_ultoa
  sa: SDL_ulltoa

  </details>

  **C implementation:** [SDL_string.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1156)

  Source: [SDL_stdinc.h:3482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3482) · [SDL_stdinc.h:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a733801d82d10395).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_uitoa](https://wiki.libsdl.org/SDL3/SDL_uitoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8882)

  Convert an unsigned long long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8882):**

  ```lm2
  text\sdl\ulltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget null terminator
  bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_lltoa
  sa: SDL_uitoa
  sa: SDL_ultoa

  </details>

  **C implementation:** [SDL_string.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1230)

  Source: [SDL_stdinc.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3596) · [SDL_stdinc.h:3622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932f2d84567e4f19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ulltoa](https://wiki.libsdl.org/SDL3/SDL_ulltoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L8866)

  Convert an unsigned long integer into a string.

  **Result:** `str`.

  **Call shape [`SDL_ultoa`](../../docs/core_catalog/bindings/text.lm2#L8866):**

  ```lm2
  text\sdl\ultoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This requires a radix to specified for string format. Specifying 10
  produces a decimal number, 16 hexadecimal, etc. Must be in the range of 2
  to 36.

  Note that this function will overflow a buffer if `str` is not large enough
  to hold the output! It may be safer to use SDL_snprintf to clamp output, or
  SDL_asprintf to allocate a buffer. Otherwise, it doesn't hurt to allocate
  much more space than you expect to use (and don't forget null terminator
  bytes, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ltoa
  sa: SDL_uitoa
  sa: SDL_ulltoa

  </details>

  **C implementation:** [SDL_string.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1188)

  Source: [SDL_stdinc.h:3538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3538) · [SDL_stdinc.h:3564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3564)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7b6256644deb7a31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ultoa](https://wiki.libsdl.org/SDL3/SDL_ultoa) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8834)

  This works exactly like vasprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes in the newly-allocated string, not counting
  the null-terminator char, or a negative value on error.

  **Call shape [`SDL_vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8834):**

  ```lm2
  text\sdl\vasprintf(input_strp input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions identically to SDL_asprintf(), except it takes a `va_list`
  instead of using `...` variable arguments.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-2434)

  Source: [SDL_stdinc.h:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4265) · [SDL_stdinc.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d283a1daa3984a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_vasprintf](https://wiki.libsdl.org/SDL3/SDL_vasprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903)

  This works exactly like vsnprintf() but doesn't require access to a C runtime.

  **Result:** the number of bytes that should be written, not counting the
  null-terminator char, or a negative value on error.

  **Call form `SDL_vsnprintf`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  Functions identically to SDL_snprintf(), except it takes a `va_list`
  instead of using `...` variable arguments.

  NOLINTNEXTLINE(readability-non-const-parameter)

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation — source variants:** [SDL_string.c:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-1830) · [SDL_string.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-2132)

  Source: [SDL_string.c:2131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_string.c#L2131) · [SDL_stdinc.h:4195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_vsnprintf](https://wiki.libsdl.org/SDL3/SDL_vsnprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\vswprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab)

  This works exactly like vswprintf() but doesn't require access to a C runtime.

  **Result:** the number of wide characters that should be written, not counting
  the null-terminator char, or a negative value on error.

  **Call form `SDL_vswprintf`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  Functions identically to SDL_swprintf(), except it takes a `va_list`
  instead of using `...` variable arguments.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-2355)

  Source: [SDL_stdinc.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4215) · [SDL_stdinc.h:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4234)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_vswprintf](https://wiki.libsdl.org/SDL3/SDL_vswprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L864)

  create a string representation of an int, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_itoa`](../../docs/core_catalog/bindings/text.lm2#L864):**

  ```lm2
  text\apr\itoa(input_p input_n)
  ```

  <a id="worked-capi_169b2b30c2c15c0e"></a>
  **LMX example · `apr_itoa`**

  Save the address returned by `itoa` and check it before accessing the data.

  ```lm2
  @char: address text\apr\itoa(p n)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [apr_strings.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-360)

  Source: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_169b2b30c2c15c0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L878)

  create a string representation of a long, allocated from a pool

  **Result:** The string representation of the number

  **Call shape [`apr_ltoa`](../../docs/core_catalog/bindings/text.lm2#L878):**

  ```lm2
  text\apr\ltoa(input_p input_n)
  ```

  **C implementation:** [apr_strings.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=en#line-384)

  Source: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ba5a73ada0e04b16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\psprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d)

  printf-style style printing routine. The data is output to a string allocated from a pool ... The arguments to use while printing the data

  **Result:** The new string

  **Call form `apr_psprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_pools.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2351)

  Source: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L797)

  printf-style style printing routine. The data is output to a string allocated from a pool

  **Result:** The new string

  **Call shape [`apr_pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L797):**

  ```lm2
  text\apr\pvsprintf(input_p input_fmt input_ap)
  ```

  **C implementation — source variants:** [apr_pools.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1332) · [apr_pools.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2192)

  Source: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b2950deafd0f3167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119)

  snprintf routine based on apr_vformatter. This means it understands the same extensions. ... The arguments to use to fill out the format string.

  **Call form `apr_snprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_snprintf.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=en#line-1355)

  Source: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L283)

  apr_vformatter() is a generic printf-style formatting routine with some extensions.

  **Call shape [`apr_vformatter`](../../docs/core_catalog/bindings/text.lm2#L283):**

  ```lm2
  text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The extensions are:

  - %%pA takes a struct in_addr *, and prints it as a.b.c.d
  - %%pI takes an apr_sockaddr_t * and prints it as a.b.c.d:port or
  \[ipv6-address\]:port
  - %%pT takes an apr_os_thread_t * and prints it in decimal
  ('0' is printed if !APR_HAS_THREADS)
  - %%pt takes an apr_os_thread_t * and prints it in hexadecimal
  ('0' is printed if !APR_HAS_THREADS)
  - %%pm takes an apr_status_t * and prints the appropriate error
  string (from apr_strerror) corresponding to that error code.
  - %%pp takes a void * and outputs it in hex
  - %%pB takes a apr_uint32_t * as bytes and outputs it's apr_strfsize
  - %%pF same as above, but takes a apr_off_t *
  - %%pS same as above, but takes a apr_size_t *

  %%pA, %%pI, %%pT, %%pp are available from APR 1.0.0 onwards (and in 0.9.x).
  %%pt is only available from APR 1.2.0 onwards.
  %%pm, %%pB, %%pF and %%pS are only available from APR 1.3.0 onwards.

  The %%p hacks are to force gcc's printf warning code to skip
  over a pointer argument without complaining.  This does
  mean that the ANSI-style %%p (output a void * in hex format) won't
  work as expected at all, but that seems to be a fair trade-off
  for the increased robustness of having printf-warnings work.

  Additionally, apr_vformatter allows for arbitrary output methods
  using the apr_vformatter_buff and flush_func.

  The apr_vformatter_buff has two elements curpos and endpos.
  curpos is where apr_vformatter will write the next byte of output.
  It proceeds writing output to curpos, and updating curpos, until
  either the end of output is reached, or curpos == endpos (i.e. the
  buffer is full).

  If the end of output is reached, apr_vformatter returns the
  number of bytes written.

  When the buffer is full, the flush_func is called.  The flush_func
  can return -1 to indicate that no further output should be attempted,
  and apr_vformatter will return immediately with -1.  Otherwise
  the flush_func should flush the buffer in whatever manner is
  appropriate, re apr_pool_t nitialize curpos and endpos, and return 0.

  Note that flush_func is only invoked as a result of attempting to
  write another byte at curpos when curpos >= endpos.  So for
  example, it's possible when the output exactly matches the buffer
  space available that curpos == endpos will be true when
  apr_vformatter returns.

  apr_vformatter does not call out to any other code, it is entirely
  self-contained.  This allows the callers to do things which are
  otherwise "unsafe".  For example, apr_psprintf uses the "scratch"
  space at the unallocated end of a block, and doesn't actually
  complete the allocation until apr_vformatter returns.  apr_psprintf
  would be completely broken if apr_vformatter were to call anything
  that used this same pool.  Similarly http_bprintf() uses the "scratch"
  space at the end of its output buffer, and doesn't actually note
  that the space is in use until it either has to flush the buffer
  or until apr_vformatter returns.

  </details>

  **C implementation:** [apr_snprintf.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=en#line-682)

  Source: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c4088f2b6183da14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L948)

  vsnprintf routine based on apr_vformatter. This means it understands the same extensions.

  **Call shape [`apr_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L948):**

  ```lm2
  text\apr\vsnprintf(input_buf input_len input_format input_ap)
  ```

  **C implementation:** [apr_snprintf.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=en#line-1387)

  Source: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_85f9c69ce458b4d0).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`text\bprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15)

  **Call form `gb_bprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8216)

  Source: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_bprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3540)

  **Call shape [`gb_bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3540):**

  ```lm2
  text\gb\bprintf_va(input_fmt input_va)
  ```

  **Implementation in header:** [gb.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8252)

  Source: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_184b8d38dc4d0146).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_bprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

- [`text\fprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726)

  **Call form `gb_fprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:8207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8207)

  Source: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3776)

  **Call shape [`gb_fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3776):**

  ```lm2
  text\gb\fprintf_va(input_f input_fmt input_va)
  ```

  **Implementation in header:** [gb.h:8244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8244)

  Source: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8e819d5b3dbe4a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

- [`text\printf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87)

  /////////////////////////////////////////////////////////////

  **Call form `gb_printf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Printing

  </details>

  **Implementation in header:** [gb.h:8188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8188)

  Source: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

- [`text\printf_err`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d)

  **Call form `gb_printf_err`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:8198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8198)

  Source: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_err](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3523)

  **Call shape [`gb_printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3523):**

  ```lm2
  text\gb\printf_err_va(input_fmt input_va)
  ```

  **Implementation in header:** [gb.h:8240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8240)

  Source: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7b0847eb18b859d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_err_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L3529)

  **Call shape [`gb_printf_va`](../../docs/core_catalog/bindings/text.lm2#L3529):**

  ```lm2
  text\gb\printf_va(input_fmt input_va)
  ```

  **Implementation in header:** [gb.h:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8236)

  Source: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fead2e0709cc710a).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

- [`text\gb\snprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca)

  **Call form `gb_snprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [gb.h:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8225)

  Source: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_snprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3762)

  **Call shape [`gb_snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3762):**

  ```lm2
  text\gb\snprintf_va(input_str input_n input_fmt input_va)
  ```

  **Implementation in header:** [gb.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8461)

  Source: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dcc9df44a241286a).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_snprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9506)

  **Call shape [`stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9506):**

  ```lm2
  text\stb\stbsp_set_separators(input_comma input_period)
  ```

  **Implementation in header:** [stb_sprintf.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-274)

  Source: [stb_sprintf.h:214](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L214) · [stb_sprintf.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c2548970fa8dcf88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b)

  **Call form `stbsp_snprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [stb_sprintf.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1460)

  Source: [stb_sprintf.h:211](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L211) · [stb_sprintf.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111)

  **Call form `stbsp_sprintf`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [stb_sprintf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1376)

  Source: [stb_sprintf.h:210](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L210) · [stb_sprintf.h:1376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9554)

  **Call shape [`stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9554):**

  ```lm2
  text\stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
  ```

  **Implementation in header:** [stb_sprintf.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1430)

  Source: [stb_sprintf.h:209](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L209) · [stb_sprintf.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_4f546e3a07ae66df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9538)

  **Call shape [`stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9538):**

  ```lm2
  text\stb\stbsp_vsprintf(input_buf input_fmt input_va)
  ```

  **Implementation in header:** [stb_sprintf.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-1472)

  Source: [stb_sprintf.h:208](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L208) · [stb_sprintf.h:1472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L1472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_559c22560b0d2966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9524)

  **Call shape [`stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9524):**

  ```lm2
  text\stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
  ```

  **Implementation in header:** [stb_sprintf.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=en#line-349)

  Source: [stb_sprintf.h:213](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_sprintf.h#L213) · [stb_sprintf.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L349)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_c77a61bc6bff860e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8 text, a code point or destination string. Out_codepoint receives a decoded character; replacement supplies a replacement character/string. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3602)

  **Call shape [`gb_string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3602):**

  ```lm2
  text\gb\string_append_rune(input_str input_r)
  ```

  **Implementation in header:** [gb.h:6616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6616)

  Source: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0b53356c53fb5f1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L12030)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive.

  **Call shape [`utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L12030):**

  ```lm2
  text\utf8\utf8casecmp(input_src1 input_src2)
  ```

  **Implementation in header:** [utf8.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-322)

  Source: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_e6711380456bad58).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8casecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L12011)

  The position of the utf8 string needle in the utf8 string haystack, case insensitive.

  **Call shape [`utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L12011):**

  ```lm2
  text\utf8\utf8casestr(input_haystack input_needle)
  ```

  **Implementation in header:** [utf8.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-997)

  Source: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_232a6c001a15f2c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8casestr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11965)

  Append the utf8 string src onto the utf8 string dst.

  **Call shape [`utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11965):**

  ```lm2
  text\utf8\utf8cat(input_dst input_src)
  ```

  **Implementation in header:** [utf8.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-352)

  Source: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_2906612735113e7f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11952)

  Write a codepoint to the given string, and return the address to the next place after the written codepoint. Pass how many bytes left in the buffer to n. If there is not enough space for the codepoint, this function returns null.

  **Call shape [`utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11952):**

  ```lm2
  text\utf8\utf8catcodepoint(input_str input_chr input_n)
  ```

  **Implementation in header:** [utf8.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1265)

  Source: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_4a78281581f3d204).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8catcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11905)

  Find the first match of the utf8 codepoint chr in the utf8 string src.

  **Call shape [`utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11905):**

  ```lm2
  text\utf8\utf8chr(input_src input_chr)
  ```

  **Implementation in header:** [utf8.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-371)

  Source: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_886733e3c7c58baf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8chr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L12037)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively.

  **Call shape [`utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L12037):**

  ```lm2
  text\utf8\utf8cmp(input_src1 input_src2)
  ```

  **Implementation in header:** [utf8.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-412)

  Source: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_35d7f1dc07c470be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11782)

  Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the next utf8 codepoint after the current one in str.

  **Call shape [`utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11782):**

  ```lm2
  text\utf8\utf8codepoint(input_str input_out_codepoint)
  ```

  **Implementation in header:** [utf8.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1212)

  Source: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_39a4a737ac469144).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

  <a id="scenario-data_utf8_walk"></a>
  **Walk a string by code points**

  A, Greek omega and a smiley use different byte lengths in UTF-8. The decoder returns the next code-point address, so the caller need not compute character widths.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Walk:
      return: int
      run:
          []char: cursorBytes "AΩ🙂\0"
          @text\utf8\const_utf8_int8_t: cursor @cursorBytes[0]
          text\utf8\utf8_int32_t: codepoint 0
          Standard\assert(text\utf8valid(cursor) = 0)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x41)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x3A9)
          cursor := text\utf8codepoint(cursor, @codepoint)
          Standard\assert(codepoint = 0x1F642 && cursor[0] = 0)
          Standard\puts("U+0041 U+03A9 U+1F642")
          return: 0
  ```

  The decoded values are U+0041, U+03A9 and U+1F642, followed by the terminating zero. Walking the input does not modify it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.lm3&lang=en&ref=main#line-1)

- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L12107)

  Calculates the size of the next utf8 codepoint in str.

  **Call shape [`utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L12107):**

  ```lm2
  text\utf8\utf8codepointcalcsize(input_str)
  ```

  **Implementation in header:** [utf8.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1237)

  Source: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_ccb68f0c180bb2ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepointcalcsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L12186)

  Returns the size of the given codepoint in bytes.

  **Call shape [`utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L12186):**

  ```lm2
  text\utf8\utf8codepointsize(input_chr)
  ```

  **Implementation in header:** [utf8.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1253)

  Source: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_53f1a42c1a9d876a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepointsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

- [`text\utf8coll`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e)

  **Call form `utf8coll`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8coll](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11972)

  Copy the utf8 string src onto the memory allocated in dst.

  **Call shape [`utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11972):**

  ```lm2
  text\utf8\utf8cpy(input_dst input_src)
  ```

  **Implementation in header:** [utf8.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-432)

  Source: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_fac68830b9d34f04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L12063)

  Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints not from the utf8 string reject.

  **Call shape [`utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L12063):**

  ```lm2
  text\utf8\utf8cspn(input_src input_reject)
  ```

  **Implementation in header:** [utf8.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-448)

  Source: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_635fb3bca4c57100).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cspn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L12074)

  Duplicate the utf8 string src by getting its size, malloc'ing a new buffer copying over the data, and returning that. Or 0 if malloc failed.

  **Call shape [`utf8dup`](../../docs/core_catalog/bindings/text.lm2#L12074):**

  ```lm2
  text\utf8\utf8dup(input_src)
  ```

  **Implementation in header:** [utf8.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-499)

  Source: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_02dc4a6cd8914159).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8dup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11921)

  Duplicate the utf8 string src by getting its size, calling alloc_func_ptr to copy over data to a new buffer, and returning that. Or 0 if alloc_func_ptr returned null.

  **Call shape [`utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11921):**

  ```lm2
  text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
  ```

  **Implementation in header:** [utf8.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-503)

  Source: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_bf9266591a899e9c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8dup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

- [`text\utf8fry`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f)

  **Call form `utf8fry`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8fry](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L12170)

  Returns 1 if the given character is lowercase, or 0 if it is not.

  **Call shape [`utf8islower`](../../docs/core_catalog/bindings/text.lm2#L12170):**

  ```lm2
  text\utf8\utf8islower(input_chr)
  ```

  **Implementation in header:** [utf8.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1309)

  Source: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6cdf68dd97272057).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8islower](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L12176)

  Returns 1 if the given character is uppercase, or 0 if it is not.

  **Call shape [`utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L12176):**

  ```lm2
  text\utf8\utf8isupper(input_chr)
  ```

  **Implementation in header:** [utf8.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1313)

  Source: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_b5e22c2dc6c171c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8isupper](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L12117)

  Number of utf8 codepoints in the utf8 string str, excluding the null terminating byte.

  **Call shape [`utf8len`](../../docs/core_catalog/bindings/text.lm2#L12117):**

  ```lm2
  text\utf8\utf8len(input_str)
  ```

  **Implementation in header:** [utf8.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-542)

  Source: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_4fda53d8fdb7c33c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8len](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

  <a id="scenario-data_utf8_lengths"></a>
  **Distinguish UTF-8 characters from bytes**

  Validate UTF-8 and then measure the string in two ways. Code-point count describes its Unicode contents, while byte count determines the buffer size.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Lengths:
      return: int
      run:
          []char: inputBytes "Привет, LMX!\0"
          @text\utf8\const_utf8_int8_t: input @inputBytes[0]
          Standard\assert(text\utf8valid(input) = 0)
          size_t: characters text\utf8len(input)
          size_t: bytes text\utf8size_lazy(input)
          Standard\assert(characters = 12 && bytes = 18)
          Standard\assert(characters = 12 && bytes = 18)
          Standard\puts("code points: 12, bytes: 18")
          return: 0
  ```

  Привет, LMX! contains 12 code points and occupies 18 bytes without the terminating zero. Each code point is a separate visible character in this example.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.lm3&lang=en&ref=main#line-1)

- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L12243)

  Transform the given string into all lowercase codepoints.

  **Call shape [`utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L12243):**

  ```lm2
  text\utf8\utf8lwr(input_str)
  ```

  **Implementation in header:** [utf8.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1317)

  Source: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_0e0831e3724ca341).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8lwr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

  <a id="scenario-data_utf8_case"></a>
  **Compare and lowercase Unicode text**

  First compare two Cyrillic strings without regard to case. Make a separate copy before lowercasing, because the original string literal is read-only.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Case:
      return: int
      run:
          []char: upperWord "ПРИВЕТ\0"
          []char: lowerWord "привет\0"
          @text\utf8\utf8_int8_t: lower text\utf8dup(@upperWord[0])
          Standard\assert(lower != 0)
          Standard\assert(text\utf8casecmp(@upperWord[0], @lowerWord[0]) = 0)
          text\utf8lwr(lower)
          Standard\assert(text\utf8cmp(lower, @lowerWord[0]) = 0)
          Standard\puts(lower)
          Standard\free(lower)
          return: 0
  ```

  ПРИВЕТ and привет compare equal in this mode. The lowercased copy contains привет and is released after printing.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.lm3&lang=en&ref=main#line-1)

- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12196)

  Make a codepoint lower case if possible.

  **Call shape [`utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12196):**

  ```lm2
  text\utf8\utf8lwrcodepoint(input_cp)
  ```

  **Implementation in header:** [utf8.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1351)

  Source: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_e81d3fcc84c908a8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8lwrcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11935)

  Given a null-terminated string, makes the string valid by replacing invalid codepoints with a 1-byte replacement. Returns 0 on success.

  **Call shape [`utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11935):**

  ```lm2
  text\utf8\utf8makevalid(input_str input_replacement)
  ```

  **Implementation in header:** [utf8.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1146)

  Source: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_972e0758a5a5fff8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8makevalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11819)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive. Checking at most n bytes of each utf8 string.

  **Call shape [`utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11819):**

  ```lm2
  text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
  ```

  **Implementation in header:** [utf8.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-576)

  Source: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_d41ec3b26ed672ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncasecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11988)

  Append the utf8 string src onto the utf8 string dst, writing at most n+1 bytes. Can produce an invalid utf8 string if n falls partway through a utf8 codepoint.

  **Call shape [`utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11988):**

  ```lm2
  text\utf8\utf8ncat(input_dst input_src input_n)
  ```

  **Implementation in header:** [utf8.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-650)

  Source: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_9ffd9125ac9cdca7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11828)

  Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively. Checking at most n bytes of each utf8 string.

  **Call shape [`utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11828):**

  ```lm2
  text\utf8\utf8ncmp(input_src1 input_src2 input_n)
  ```

  **Implementation in header:** [utf8.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-671)

  Source: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_cde14fea8273125d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11998)

  Copy the utf8 string src onto the memory allocated in dst. Copies at most n bytes. If n falls partway through a utf8 codepoint, or if dst doesn't have enough room for a null terminator, the final string will be cut short to preserve utf8 validity.

  **Call shape [`utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11998):**

  ```lm2
  text\utf8\utf8ncpy(input_dst input_src input_n)
  ```

  **Implementation in header:** [utf8.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-688)

  Source: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_aec90389b03506c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11842)

  Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

  **Call shape [`utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11842):**

  ```lm2
  text\utf8\utf8ndup(input_src input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a new string if successful, 0 otherwise

  </details>

  **Implementation in header:** [utf8.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-725)

  Source: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6b3da43c17b9d43c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ndup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11892)

  Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

  **Call shape [`utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11892):**

  ```lm2
  text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a new string if successful, 0 otherwise.

  </details>

  **Implementation in header:** [utf8.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-729)

  Source: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_f049d65b26e393db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ndup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11866)

  Similar to utf8len, except that only at most n bytes of src are looked.

  **Call shape [`utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11866):**

  ```lm2
  text\utf8\utf8nlen(input_str input_n)
  ```

  **Implementation in header:** [utf8.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-546)

  Source: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_c987edc43b55b993).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nlen](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11874)

  Similar to utf8size, except that only at most n bytes of src are looked and the null terminating byte is excluded.

  **Call shape [`utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11874):**

  ```lm2
  text\utf8\utf8nsize_lazy(input_str input_n)
  ```

  **Implementation in header:** [utf8.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-900)

  Source: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_b5f9fa92914e7c0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nsize_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11854)

  Similar to utf8valid, except that only at most n bytes of src are looked.

  **Call shape [`utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11854):**

  ```lm2
  text\utf8\utf8nvalid(input_str input_n)
  ```

  **Implementation in header:** [utf8.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1047)

  Source: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_1b75e8745ea98eec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nvalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L12087)

  Locates the first occurrence in the utf8 string str of any byte in the utf8 string accept, or 0 if no match was found.

  **Call shape [`utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L12087):**

  ```lm2
  text\utf8\utf8pbrk(input_str input_accept)
  ```

  **Implementation in header:** [utf8.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-844)

  Source: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6d5a7259e943a550).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8pbrk](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11803)

  Find the last match of the utf8 codepoint chr in the utf8 string src.

  **Call shape [`utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11803):**

  ```lm2
  text\utf8\utf8rchr(input_src input_chr)
  ```

  **Implementation in header:** [utf8.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-772)

  Source: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_8fd7400b89d99c6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8rchr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11790)

  Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the previous utf8 codepoint before the current one in str.

  **Call shape [`utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11790):**

  ```lm2
  text\utf8\utf8rcodepoint(input_str input_out_codepoint)
  ```

  **Implementation in header:** [utf8.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1678)

  Source: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_7f0cca0d23648775).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8rcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L12123)

  Number of bytes in the utf8 string str, including the null terminating byte.

  **Call shape [`utf8size`](../../docs/core_catalog/bindings/text.lm2#L12123):**

  ```lm2
  text\utf8\utf8size(input_str)
  ```

  <a id="worked-capi_c88f69cfeff3c4d1"></a>
  **LMX example · `utf8size`**

  Collect the inputs of `utf8size` in one method description.

  ```lm2
  ReadUtf8size:
      @text\utf8\const_utf8_int8_t: str
      return: text\utf8\utf8_nonnull_utf8_pure_size_t
      run:
          return: text\utf8\utf8size(str)
  ```

  Calling `run` yields a `utf8_nonnull_utf8_pure_size_t` value that another method of the same input type can receive.

  **Implementation in header:** [utf8.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-892)

  Source: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_c88f69cfeff3c4d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8size](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L12129)

  Similar to utf8size, except that the null terminating byte is excluded.

  **Call shape [`utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L12129):**

  ```lm2
  text\utf8\utf8size_lazy(input_str)
  ```

  **Implementation in header:** [utf8.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-896)

  Source: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_1cdde520273e7e30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8size_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L12050)

  Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints from the utf8 string accept.

  **Call shape [`utf8spn`](../../docs/core_catalog/bindings/text.lm2#L12050):**

  ```lm2
  text\utf8\utf8spn(input_src input_accept)
  ```

  **Implementation in header:** [utf8.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-908)

  Source: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_2ac0db37a43cd112).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8spn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L12018)

  The position of the utf8 string needle in the utf8 string haystack.

  **Call shape [`utf8str`](../../docs/core_catalog/bindings/text.lm2#L12018):**

  ```lm2
  text\utf8\utf8str(input_haystack input_needle)
  ```

  **Implementation in header:** [utf8.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-962)

  Source: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_f4cc4fb5c2d48869).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8str](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L12249)

  Transform the given string into all uppercase codepoints.

  **Call shape [`utf8upr`](../../docs/core_catalog/bindings/text.lm2#L12249):**

  ```lm2
  text\utf8\utf8upr(input_str)
  ```

  **Implementation in header:** [utf8.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1334)

  Source: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_7e21b60a12aeec03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8upr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12202)

  Make a codepoint upper case if possible.

  **Call shape [`utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12202):**

  ```lm2
  text\utf8\utf8uprcodepoint(input_cp)
  ```

  **Implementation in header:** [utf8.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1514)

  Source: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_6a51423fc7c61027).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8uprcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L12097)

  Return 0 on success, or the position of the invalid utf8 codepoint on failure.

  **Call shape [`utf8valid`](../../docs/core_catalog/bindings/text.lm2#L12097):**

  ```lm2
  text\utf8\utf8valid(input_str)
  ```

  **Implementation in header:** [utf8.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1043)

  Source: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_35a450c3f204b811).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8valid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

<a id="example-capi_53f1a42c1a9d876a"></a>
### LMX example · `utf8codepointsize`

Size a UTF-8 string containing one euro sign, Unicode code point `U+20AC`.

```lm2
EuroSignStorage:
    return: size_t
    run:
        text\utf8\utf8_int32_t: codePoint 0x20AC
        size_t: bytes text\utf8\utf8codepointsize(codePoint)
        return: bytes + 1
```

The character occupies 3 bytes. A zero-terminated copy needs 4 bytes.

[`utf8codepointsize`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_53f1a42c1a9d876a) · [Reference inputs](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L61)

**Practical examples**

- [Compare and lowercase Unicode text](../../docs/core_catalog/bindings/help/text_paths_utf8.md#scenario-data_utf8_case)
- [Distinguish UTF-8 characters from bytes](../../docs/core_catalog/bindings/help/text_paths_utf8.md#scenario-data_utf8_lengths)
- [Walk a string by code points](../../docs/core_catalog/bindings/help/text_paths_utf8.md#scenario-data_utf8_walk)
