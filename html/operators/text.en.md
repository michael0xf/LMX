# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Adapters](../../docs/core_catalog/bindings/core_helpers_ryu.lm3) | Shortest round-trip binary-floating-point conversion plus fixed/exponential formatting. |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3) | Match a compact subset of regular expressions and report both the match position and length. |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3) | Intern byte strings in a shared reference-counted table so equal strings can share identity. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Pool-allocated strings, escaping, splitting and formatting. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Portable string functions, formatting and UTF-8 conversion. |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_paths_utf8.lm3) | UTF-8 string helpers distinguish code points from the number of bytes needed to encode them. |

## Related groups

- [Fonts](text-font.en.md) — `text\font`.
- [Regular expressions](text-regex.en.md) — `text\regex`.
- [Text search](text-search.en.md) — `text\search`.
- [Unicode text](text-unicode.en.md) — `text\unicode`.

## Standard methods

### Text search and transformations

| Method | Form | Action |
| --- | --- | --- |
| [`text\compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L98) | `compare(first, second, order)` | Compare byte strings lexicographically and return -1, 0 or 1. Defaults: `order` — `0`. |
| [`text\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L297) | `format(value, base)` | Format an exact integer in a radix from 2 to 36. Defaults: `base` — `10`. |
| [`text\indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L49) | `indexOf(text, part, start, same)` | Find the first byte substring from the supplied position, or -1 if absent. Defaults: `start` — `0`, `same` — `0`. |
| [`text\lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L60) | `lastIndexOf(text, part, start, same)` | Find the last byte substring at or before the supplied position. Defaults: `start` — `length(text)`, `same` — `0`. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L214) | `padLeft(text, width, fill)` | Pad text on the left with repetitions of the fill value up to the specified width. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L220) | `padRight(text, width, fill)` | Pad text on the right with repetitions of the fill value up to the specified width. |
| [`text\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L327) | `parse(text, base)` | Parse the whole string as an exact signed integer in a radix from 2 to 36. Defaults: `base` — `10`. |
| [`text\removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L281) | `removePrefix(text, affix, same)` | Remove one matching literal prefix. Defaults: `same` — `0`. |
| [`text\removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L287) | `removeSuffix(text, affix, same)` | Remove one matching literal suffix. Defaults: `same` — `0`. |
| [`text\translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L231) | `translate(text, from, to, same)` | Replace bytes simultaneously using two equal-length alphabets. Defaults: `same` — `0`. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L164) | `trim(text, chars, predicate, same)` | Remove selected boundary characters from both ends of text. Defaults: `predicate` — `0`, `same` — `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L176) | `trimEnd(text, chars, predicate, same)` | Remove selected characters from the end of text. Defaults: `predicate` — `0`, `same` — `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L170) | `trimStart(text, chars, predicate, same)` | Remove selected characters from the beginning of text. Defaults: `predicate` — `0`, `same` — `0`. |

### Sequence and text profiles

| Method | Form | Action |
| --- | --- | --- |
| [`text\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L114) (text) | `cycle(items, count, rejectNegative)` | Repeat text a specified finite number of times. Defaults: `rejectNegative` — `0`. |
| [`text\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L104) (text) | `join(parts, separator)` | Join text parts with the supplied separator. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L92) (text) | `padLeft(text, width, fill)` | Pad text on the left to the specified width; the profile supplies a default space. `fill` defaults to one space. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L95) (text) | `padRight(text, width, fill)` | Pad text on the right to the specified width; the profile supplies a default space. `fill` defaults to one space. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L76) (text) | `trim(text, chars, predicate, same)` | Remove selected characters from both ends of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L82) (text) | `trimEnd(text, chars, predicate, same)` | Remove selected characters from the end of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L79) (text) | `trimStart(text, chars, predicate, same)` | Remove selected characters from the beginning of text; the profile supplies a default whitespace set. By default, `chars` selects whitespace; `predicate` and `same` are `0`. |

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

- [`text\SDL_GUIDToString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46186) — Get an ASCII string representation for a given SDL_GUID.
- [`text\SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49033) — Report the user's preferred locale.
- [`text\SDL_StringToGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56125) — Convert a GUID string into a SDL_GUID structure.
- [`text\SDL_strlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58262) — This works exactly like strlen() but doesn't require access to a C runtime.
- [`text\SDL_strlwr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58274) — Convert a string to lowercase.
- [`text\SDL_strnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58327) — This works exactly like strnlen() but doesn't require access to a C runtime.
- [`text\SDL_strnstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58340) — Search a string, up to n bytes, for the first instance of a specific substring.
- [`text\SDL_strpbrk`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58354) — Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.
- [`text\SDL_strrev`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58380) — Reverse a string's contents.
- [`text\SDL_strupr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58488) — Convert a string to uppercase.
- [`text\apr_cstr_atoui`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5608) — Parse the C string str into an unsigned 32 bit number, and return it in *n.
- [`text\apr_cstr_atoui64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5621) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\apr_cstr_count_newlines`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5661)
- [`text\apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5699) — Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix.
- [`text\apr_filepath_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7102)
- [`text\apr_off_t_toa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7887) — create a string representation of an apr_off_t, allocated from a pool
- [`text\apr_strfsize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11350) — Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string.
- [`text\gb_str_has_prefix`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5489)
- [`text\gb_str_has_suffix`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5502)
- [`text\gb_str_to_f32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5515)
- [`text\gb_str_to_f64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5528)
- [`text\gb_str_to_i64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5541)
- [`text\gb_str_to_u64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5567)
- [`text\gb_string_capacity`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5723)
- [`text\gb_string_clear`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5735)
- [`text\gb_string_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5760)
- [`text\gb_string_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5772)
- [`text\gb_string_make`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5784)
- [`text\gb_string_make_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5797)
- [`text\gb_string_make_reserve`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5811)
- [`text\gb_string_set`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5837)
- [`text\gb_strlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5889)
- [`text\gb_strnlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5929)
- [`text\gb_strrev`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5942)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1204)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1242)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1281)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1294)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1308)
- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L81)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L110)
- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L150) — Destroy an unreffed lwc_string.
- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L162)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Example: `text\lwc_intern_string`

Intern the three ASCII bytes LMX and verify the stored byte length and content.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libwapcaplet\capi_6ed903f5d6d05d4f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `s` | Three readable ASCII bytes L,M,X. |
| `slen` | `3` — Byte count; input need not include a terminal NUL. |
| `ret` | Writable native lwc_string pointer slot initialized to null; retain the returned reference until checks finish. |

Conditions of this example:

- Admit the lwc_error projection; check and release the returned reference with lwc_string_unref after use.
- The intern table is shared state; follow the retained library ownership/concurrency contract rather than copying raw string pointers.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L91)

<a id="purpose-classification"></a>
## Character classes and case

Predicates classify a character as a digit, letter, whitespace or punctuation. Byte and Unicode interfaces take different units; case conversion follows the selected family.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | A tested character or source/destination for case conversion; hash/ret receives the corresponding string-query result. |

- [`text\SDL_isalnum`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42096) — Query if a character is alphabetic (a letter) or a number.
- [`text\SDL_isalpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42104) — Query if a character is alphabetic (a letter).
- [`text\SDL_isblank`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42112) — Report if a character is blank (a space or tab).
- [`text\SDL_iscntrl`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42120) — Report if a character is a control character.
- [`text\SDL_isdigit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42128) — Report if a character is a numeric digit.
- [`text\SDL_isgraph`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42136) — Report if a character is any "printable" except space.
- [`text\SDL_islower`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42160) — Report if a character is lower case.
- [`text\SDL_isprint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42184) — Report if a character is "printable".
- [`text\SDL_ispunct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42192) — Report if a character is a punctuation mark.
- [`text\SDL_isspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42200) — Report if a character is whitespace.
- [`text\SDL_isupper`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42208) — Report if a character is upper case.
- [`text\SDL_isxdigit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42216) — Report if a character is a hexadecimal digit.
- [`text\SDL_strcasestr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58183) — Search a UTF-8 string for the first instance of a specific substring, case-insensitively.
- [`text\SDL_tolower`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42362) — Convert low-ASCII English letters to lowercase.
- [`text\SDL_toupper`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42370) — Convert low-ASCII English letters to uppercase.
- [`text\apr_collapse_spaces`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5543) — Remove all whitespace from a string
- [`text\gb_str_to_lower`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5555)
- [`text\gb_str_to_upper`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5581)
- [`text\gb_string_available_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5711)
- [`text\gb_string_make_space_for`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5824)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L564)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L572)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L580)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L588)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L596)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L604)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L612)
- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L620)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L628)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L636)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L644)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L652)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L660)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L681)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L689)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L697)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L123) — Retrieve a hash value for the caseless content of the string.
- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L174) — Optain a lowercased lwc_string from given lwc_string.

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Strings to compare, a searched character or an accepted/rejected character set. Flags selects matching mode; matchlength receives the matched range length. |

- [`text\SDL_strcasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58170) — Compare two null-terminated UTF-8 strings, case-insensitively.
- [`text\SDL_strchr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58196) — Search a string for the first instance of a specific byte.
- [`text\SDL_strcmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58209) — Compare two null-terminated UTF-8 strings.
- [`text\SDL_strncasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58286) — Compare two UTF-8 strings, case-insensitively, up to a number of bytes.
- [`text\SDL_strncmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58300) — Compare two UTF-8 strings up to a number of bytes.
- [`text\SDL_strrchr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58367) — Search a string for the last instance of a specific byte.
- [`text\SDL_strstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58392) — Search a string for the first instance of a specific substring.
- [`text\apr_cstr_casecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5634) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\apr_cstr_casecmpn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5647) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5673)
- [`text\apr_cstr_match_list`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5686)
- [`text\apr_fnmatch`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7142) — Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH.
- [`text\apr_fnmatch_test`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7156) — Determine if the given pattern is a regular expression.
- [`text\apr_match_glob`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7747) — Find all files that match a specified pattern in a directory.
- [`text\apr_strnatcasecmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11379) — Do a natural order comparison of two strings ignoring the case of the strings.
- [`text\apr_strnatcmp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11392) — Do a natural order comparison of two strings.
- [`text\gb_strcmp`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5593)
- [`text\gb_string_are_equal`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5698)
- [`text\gb_strncmp`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5901)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1165)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1178)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1191)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1217)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1254)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1321)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1334)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1347)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L136) — Check if two interned strings are case-insensitively equal.
- [`text\re_compile`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L36)
- [`text\re_match`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L48)
- [`text\re_matchp`](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3#L62)

<a id="example-capi_25f09bf8f4ed9160"></a>
### Example: `text\re_match`

Match a+ in caaab: the match begins at offset 1 and spans 3 bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tiny_regex_c\capi_25f09bf8f4ed9160(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pattern` | NUL-terminated ASCII regular expression "a+". |
| `text` | NUL-terminated ASCII text "caaab". |
| `matchlength` | Writable native int initialized to a sentinel before the call. |

Conditions of this example:

- Serialize overlapping uses of this implementation or use separate isolated instances; re_compile uses static storage.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L77)

<a id="purpose-editing"></a>
## Copying, joining and editing

Copying and concatenation require sufficient destination capacity. Allocating functions return a new buffer; bounded variants report length or remaining space according to their contract.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Destination and copy/join sources with their lengths. Vec/nvec supplies parts; sep_chars and chop_whitespace controls splitting and trimming. |

- [`text\SDL_strdup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58222) — Allocate a copy of a string.
- [`text\SDL_strlcat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58234)
- [`text\SDL_strlcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58248)
- [`text\SDL_strndup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58314) — Allocate a copy of a string, up to n characters.
- [`text\apr_cpystrn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5556) — When `dst_size > 0`, copy at most `dst_size - 1` bytes from `src` to `dst`, stopping at the first `NUL`, and NUL-terminate the result. When `dst_size == 0`, write nothing.
- [`text\apr_cstr_split_append`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5727) — Like apr_cstr_split(), but append to existing array instead of creating a new one.
- [`text\apr_pmemdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8704) — Duplicate a block of memory.
- [`text\apr_pstrcat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9945) — Concatenate multiple strings, allocating memory out a pool
- [`text\apr_pstrcatv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9958) — Concatenate multiple strings specified in a writev-style vector
- [`text\apr_pstrdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9973) — duplicate a string into memory allocated out of a pool
- [`text\apr_pstrmemdup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9986) — Create a null-terminated string by making a copy of a sequence of characters and appending a null byte
- [`text\apr_pstrndup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10000) — Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated
- [`text\gb_str_concat`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5472)
- [`text\gb_strcpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5606)
- [`text\gb_string_allocation_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5619)
- [`text\gb_string_append`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5631)
- [`text\gb_string_append_fmt`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5644)
- [`text\gb_string_append_length`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5658)
- [`text\gb_string_appendc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5685)
- [`text\gb_string_duplicate`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5747)
- [`text\gb_string_trim`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5850)
- [`text\gb_string_trim_space`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5863)
- [`text\gb_strlcpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5875)
- [`text\gb_strncpy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5915)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1230)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1268)
- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3#L95)

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `len`, `slen`, `srclen`, `bufsize` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Escaping/parsing output, characters and flags for the selected format. Sep sets the delimiter; token_context/cont retains the position between tokenization calls. |

- [`text\apr_cstr_split`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5712) — Divide input into substrings, interpreting any char from sep as a token separator.
- [`text\apr_cstr_tokenize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5775) — Get the next token from *str interpreting any char from sep as a token separator.
- [`text\apr_escape_echo`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6181) — Escape control characters in a string, as performed by the shell's 'echo' command.
- [`text\apr_escape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6197) — Apply entity encoding to a string.
- [`text\apr_escape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6213) — Convert binary data to a hex encoding.
- [`text\apr_escape_ldap`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6229) — Apply LDAP escaping to binary data.
- [`text\apr_escape_path`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6245) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808.
- [`text\apr_escape_path_segment`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6261) — Escape a path segment, as defined in RFC1808.
- [`text\apr_escape_shell`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6276) — Perform shell escaping on the provided string.
- [`text\apr_escape_urlencoded`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6291) — Urlencode a string, as defined in
- [`text\apr_getopt`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7209) — Parse the options initialized by apr_getopt_init().
- [`text\apr_getopt_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7224) — Initialize the arguments for parsing by apr_getopt().
- [`text\apr_getopt_long`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7239) — Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".
- [`text\apr_password_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8360) — Display a prompt and read in the password from stdin.
- [`text\apr_pescape_echo`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8593) — Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool.
- [`text\apr_pescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8607) — Apply entity encoding to a string, returning the result from a pool.
- [`text\apr_pescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8621) — Convert binary data to a hex encoding, and return the results from a pool.
- [`text\apr_pescape_ldap`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8636) — Apply LDAP escaping to binary data, and return the results from a pool.
- [`text\apr_pescape_path`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8651) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.
- [`text\apr_pescape_path_segment`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8665) — Escape a path segment, as defined in RFC1808, returning the result from a pool.
- [`text\apr_pescape_shell`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8678) — Perform shell escaping on the provided string, returning the result from the pool.
- [`text\apr_pescape_urlencoded`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8691) — Urlencode a string, as defined in returning the result from a pool.
- [`text\apr_punescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10014) — Decodes html entities or numeric character references in a string.
- [`text\apr_punescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10027) — Convert hex encoding to binary data, and return the results from a pool.
- [`text\apr_punescape_url`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10042) — Unescapes a URL, leaving reserved characters intact, returning the result from a pool.
- [`text\apr_tokenize_to_argv`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12344) — Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer
- [`text\apr_unescape_entity`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12428) — Decodes html entities or numeric character references in a string.
- [`text\apr_unescape_hex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12443) — Convert hex encoded string to binary data.
- [`text\apr_unescape_url`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12459) — Unescapes a URL, leaving reserved characters intact.

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `text`, `src` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Numeric base, end-of-parse output and permitted bounds. Delim/saveptr/state services separate incremental tokenization operations. |

- [`text\SDL_atof`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57285) — Parse a `double` from a string.
- [`text\SDL_atoi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57297) — Parse an `int` from a string.
- [`text\SDL_sscanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58156) — This works exactly like sscanf() but doesn't require access to a C runtime.
- [`text\SDL_strtod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58405) — Parse a `double` from a string.
- [`text\SDL_strtok_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58418) — This works exactly like strtok_r() but doesn't require access to a C runtime.
- [`text\SDL_strtol`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58432) — Parse a `long` from a string.
- [`text\SDL_strtoll`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58446) — Parse a `long long` from a string.
- [`text\SDL_strtoul`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58460) — Parse an `unsigned long` from a string.
- [`text\SDL_strtoull`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58474) — Parse an `unsigned long long` from a string.
- [`text\SDL_vsscanf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58637) — This works exactly like vsscanf() but doesn't require access to a C runtime.
- [`text\apr_atoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5288) — parse a base-10 numeric string into a 64-bit numeric value.
- [`text\apr_cstr_atoi`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5582) — Parse the C string str into a 32 bit number, and return it in *n.
- [`text\apr_cstr_atoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5595) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\apr_cstr_strtoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5743) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\apr_cstr_strtoui64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5759) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\apr_strtoff`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11405) — Convert a numeric string into an apr_off_t numeric value.
- [`text\apr_strtoi64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11420) — parse a numeric string into a 64-bit numeric value
- [`text\apr_strtok`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11434) — Split a string into separate null-terminated tokens.
- [`text\gb_strtok`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5954)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1360)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1373)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1387)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1401)

### Shortest and precise decimal forms

| Arguments | Meaning and use |
| --- | --- |
| `result`, `d`, `f`, `precision` | The floating-point number and Ryū output buffer. Precision sets decimal digits for fixed/exp variants; shortest variants choose the representation automatically. |

- [`text\d2exp`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L117)
- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L130)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L144)
- [`text\d2fixed`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L158)
- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L171)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L185)
- [`text\d2s`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L199)
- [`text\d2s_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L211)
- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L224)
- [`text\f2s`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L237)
- [`text\f2s_buffered`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L249)
- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/core_helpers_ryu.lm3#L262)

<a id="example-capi_03546f11cfae0158"></a>
#### Example: `text\d2s_buffered_n`

Format the double value 1 into scientific shortest-round-trip form.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_core_helpers_ryu\capi_03546f11cfae0158(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `f` | `1.0` — An exactly representable double value. |
| `result` | A writable native char buffer with at least 25 bytes of capacity. |

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L74)

### Formatting into buffers or new strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `text` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | A formatting template and values, or a number with base radix. Buf receives text, strp an allocated string; callback/flush_func receives output chunks and user state. |

- [`text\SDL_asprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57271) — This works exactly like asprintf() but doesn't require access to a C runtime.
- [`text\SDL_itoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57754) — Convert an integer into a string.
- [`text\SDL_lltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57768) — Convert a long long integer into a string.
- [`text\SDL_ltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57806) — Convert a long integer into a string.
- [`text\SDL_snprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58129) — This works exactly like snprintf() but doesn't require access to a C runtime.
- [`text\SDL_swprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58500) — This works exactly like swprintf() but doesn't require access to a C runtime.
- [`text\SDL_uitoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58515) — Convert an unsigned integer into a string.
- [`text\SDL_ulltoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58529) — Convert an unsigned long long integer into a string.
- [`text\SDL_ultoa`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58543) — Convert an unsigned long integer into a string.
- [`text\SDL_vasprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58608) — This works exactly like vasprintf() but doesn't require access to a C runtime.
- [`text\SDL_vsnprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58622) — This works exactly like vsnprintf() but doesn't require access to a C runtime.
- [`text\SDL_vswprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58651) — This works exactly like vswprintf() but doesn't require access to a C runtime.
- [`text\apr_itoa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7721) — create a string representation of an int, allocated from a pool
- [`text\apr_ltoa`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7734) — create a string representation of a long, allocated from a pool
- [`text\apr_psprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9931) — printf-style style printing routine.
- [`text\apr_pvsprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10058) — printf-style style printing routine.
- [`text\apr_snprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10846) — snprintf routine based on apr_vformatter.
- [`text\apr_vformatter`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12500)
- [`text\apr_vsnprintf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12515) — vsnprintf routine based on apr_vformatter.
- [`text\gb_bprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3380)
- [`text\gb_bprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3393)
- [`text\gb_fprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4076)
- [`text\gb_fprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4090)
- [`text\gb_printf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4993)
- [`text\gb_printf_err`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5006)
- [`text\gb_printf_err_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5019)
- [`text\gb_printf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5032)
- [`text\gb_snprintf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5427)
- [`text\gb_snprintf_va`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5442)
- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/base_stb.lm3#L2458)
- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4841)
- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4856)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4870)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/base_stb.lm3#L4885)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/base_stb.lm3#L4899)

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8 text, a code point or destination string. Out_codepoint receives a decoded character; replacement supplies a replacement character/string. |

- [`text\gb_string_append_rune`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5672)
- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L369)
- [`text\utf8casestr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L382)
- [`text\utf8cat`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L395)
- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L408)
- [`text\utf8chr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L422)
- [`text\utf8cmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L435)
- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L448)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L461)
- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L473)
- [`text\utf8coll`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L485)
- [`text\utf8cpy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L498)
- [`text\utf8cspn`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L511)
- [`text\utf8dup`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L524)
- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L536)
- [`text\utf8fry`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L550)
- [`text\utf8islower`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L562)
- [`text\utf8isupper`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L574)
- [`text\utf8len`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L586)
- [`text\utf8lwr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L598)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L610)
- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L622)
- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L635)
- [`text\utf8ncat`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L649)
- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L663)
- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L677)
- [`text\utf8ndup`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L691)
- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L704)
- [`text\utf8nlen`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L719)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L732)
- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L745)
- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L758)
- [`text\utf8rchr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L771)
- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L784)
- [`text\utf8size`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L797)
- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L809)
- [`text\utf8spn`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L821)
- [`text\utf8str`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L834)
- [`text\utf8upr`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L847)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L859)
- [`text\utf8valid`](../../docs/core_catalog/bindings/text_paths_utf8.lm3#L871)

<a id="example-capi_53f1a42c1a9d876a"></a>
### Example: `text\utf8codepointsize`

Calculate the three-byte UTF-8 width of Unicode U+20AC, the euro sign.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_paths_utf8\capi_53f1a42c1a9d876a(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_chr` | `8364` — A valid Unicode scalar value U+20AC. |

Conditions of this example:

- Supply a valid scalar value. This width helper is not a standalone validator for negative values, surrogates or values beyond Unicode's maximum.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L62)

[All operator groups](../operators.en.md)
