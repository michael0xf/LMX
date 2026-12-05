# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10610) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1535) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3684) | Memory, strings, containers, files and system services. |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8953) | Shortest round-trip binary-floating-point conversion plus fixed/exponential formatting. |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10749) | Match a compact subset of regular expressions and report both the match position and length. |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L4664) | Intern byte strings in a shared reference-counted table so equal strings can share identity. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L12) | Pool-allocated strings, escaping, splitting and formatting. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9185) | Portable string functions, formatting and UTF-8 conversion. |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L13404) | UTF-8 string helpers distinguish code points from the number of bytes needed to encode them. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L14167) — Get an ASCII string representation for a given SDL_GUID.
- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L14168) — Report the user's preferred locale.
- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L14169) — Convert a GUID string into a SDL_GUID structure.
- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L10107) — This works exactly like strlen() but doesn't require access to a C runtime.
- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L14356) — Convert a string to lowercase.
- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L10112) — This works exactly like strnlen() but doesn't require access to a C runtime.
- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L14364) — Search a string, up to n bytes, for the first instance of a specific substring.
- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L14365) — Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.
- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L10116) — Reverse a string's contents.
- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L14378) — Convert a string to uppercase.
- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L14180) — Parse the C string str into an unsigned 32 bit number, and return it in *n.
- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L14181) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L14184)
- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L14187) — Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix.
- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L14213)
- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L14280) — create a string representation of an apr_off_t, allocated from a pool
- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L14332) — Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string.
- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L14318)
- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L14319)
- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L14320)
- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L14321)
- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L14322)
- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L14324)
- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L14341)
- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L14342)
- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L14344)
- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L14345)
- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L14346)
- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L14347)
- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L14348)
- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L14350)
- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L14355)
- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L14363)
- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L14367)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L14251)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L14254)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L14257)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L14258)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L14259)
- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L14271)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L14273)
- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L14276) — Destroy an unreffed lwc_string.
- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L14277)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Example: `text\lwc_intern_string`

Intern the three ASCII bytes LMX and verify the stored byte length and content.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\libwapcaplet\prepared\lwc_intern_string(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L61) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx#L92)

<a id="purpose-classification"></a>
## Character classes and case

Predicates classify a character as a digit, letter, whitespace or punctuation. Byte and Unicode interfaces take different units; case conversion follows the selected family.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | A tested character or source/destination for case conversion; hash/ret receives the corresponding string-query result. |

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L14221) — Query if a character is alphabetic (a letter) or a number.
- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L14222) — Query if a character is alphabetic (a letter).
- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L14223) — Report if a character is blank (a space or tab).
- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L14224) — Report if a character is a control character.
- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L14225) — Report if a character is a numeric digit.
- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L14226) — Report if a character is any "printable" except space.
- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L14227) — Report if a character is lower case.
- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L14228) — Report if a character is "printable".
- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L14229) — Report if a character is a punctuation mark.
- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L14230) — Report if a character is whitespace.
- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L14231) — Report if a character is upper case.
- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L14232) — Report if a character is a hexadecimal digit.
- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L14327) — Search a UTF-8 string for the first instance of a specific substring, case-insensitively.
- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L14381) — Convert low-ASCII English letters to lowercase.
- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L14382) — Convert low-ASCII English letters to uppercase.
- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L14176) — Remove all whitespace from a string
- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L14323)
- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L14325)
- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L14340)
- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L14349)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L14235)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L14236)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L14237)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L14238)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L14239)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L14240)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L14241)
- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L14242)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L14243)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L14244)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L14245)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L14246)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L14247)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L14267)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L14268)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L14269)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L14274) — Retrieve a hash value for the caseless content of the string.
- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L14278) — Optain a lowercased lwc_string from given lwc_string.

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Strings to compare, a searched character or an accepted/rejected character set. Flags selects matching mode; matchlength receives the matched range length. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L14326) — Compare two null-terminated UTF-8 strings, case-insensitively.
- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L14328) — Search a string for the first instance of a specific byte.
- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L10103) — Compare two null-terminated UTF-8 strings.
- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L14359) — Compare two UTF-8 strings, case-insensitively, up to a number of bytes.
- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L10110) — Compare two UTF-8 strings up to a number of bytes.
- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L14366) — Search a string for the last instance of a specific byte.
- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L14368) — Search a string for the first instance of a specific substring.
- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L14182) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L14183) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L14185)
- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L14186)
- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L14214) — Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH.
- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L14215) — Determine if the given pattern is a regular expression.
- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L14279) — Find all files that match a specified pattern in a directory.
- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L14357) — Do a natural order comparison of two strings ignoring the case of the strings.
- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L14358) — Do a natural order comparison of two strings.
- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L14329)
- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L14339)
- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L14360)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L14248)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L14249)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L14250)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L14252)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L14255)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L14260)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L14261)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L14262)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L14275) — Check if two interned strings are case-insensitively equal.
- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L14305)
- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L14306)
- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L14307)

<a id="example-capi_25f09bf8f4ed9160"></a>
### Example: `text\re_match`

Match a+ in caaab: the match begins at offset 1 and spans 3 bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\tiny_regex_c\prepared\re_match(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx#L78)

<a id="purpose-editing"></a>
## Copying, joining and editing

Copying and concatenation require sufficient destination capacity. Allocating functions return a new buffer; bounded variants report length or remaining space according to their contract.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Destination and copy/join sources with their lengths. Vec/nvec supplies parts; sep_chars and chop_whitespace controls splitting and trimming. |

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L14331) — Allocate a copy of a string.
- [`text\strlcat`](../../docs/core_catalog/bindings/text.lm2#L14353)
- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L10106)
- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L14362) — Allocate a copy of a string, up to n characters.
- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L14177) — When `dst_size > 0`, copy at most `dst_size - 1` bytes from `src` to `dst`, stopping at the first `NUL`, and NUL-terminate the result. When `dst_size == 0`, write nothing.
- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L14189) — Like apr_cstr_split(), but append to existing array instead of creating a new one.
- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L14290) — Duplicate a block of memory.
- [`text\pstrcat`](../../docs/core_catalog/bindings/text.lm2#L14296) — Concatenate multiple strings, allocating memory out a pool
- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L14297) — Concatenate multiple strings specified in a writev-style vector
- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L14298) — duplicate a string into memory allocated out of a pool
- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L14299) — Create a null-terminated string by making a copy of a sequence of characters and appending a null byte
- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L14300) — Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated
- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L14317)
- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L14330)
- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L14333)
- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L14334)
- [`text\string_append_fmt`](../../docs/core_catalog/bindings/text.lm2#L14335)
- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L14336)
- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L14338)
- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L14343)
- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L14351)
- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L14352)
- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L14354)
- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L14361)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L14253)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L14256)
- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L14272)

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `len`, `slen`, `srclen`, `bufsize` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Escaping/parsing output, characters and flags for the selected format. Sep sets the delimiter; token_context/cont retains the position between tokenization calls. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L14188) — Divide input into substrings, interpreting any char from sep as a token separator.
- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L14192) — Get the next token from *str interpreting any char from sep as a token separator.
- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L14202) — Escape control characters in a string, as performed by the shell's 'echo' command.
- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L14203) — Apply entity encoding to a string.
- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L14204) — Convert binary data to a hex encoding.
- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L14205) — Apply LDAP escaping to binary data.
- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L14206) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808.
- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L14207) — Escape a path segment, as defined in RFC1808.
- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L14208) — Perform shell escaping on the provided string.
- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L14209) — Urlencode a string, as defined in
- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L14218) — Parse the options initialized by apr_getopt_init().
- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L14219) — Initialize the arguments for parsing by apr_getopt().
- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L14220) — Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".
- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L14281) — Display a prompt and read in the password from stdin.
- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L14282) — Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool.
- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14283) — Apply entity encoding to a string, returning the result from a pool.
- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14284) — Convert binary data to a hex encoding, and return the results from a pool.
- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L14285) — Apply LDAP escaping to binary data, and return the results from a pool.
- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L14286) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.
- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L14287) — Escape a path segment, as defined in RFC1808, returning the result from a pool.
- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L14288) — Perform shell escaping on the provided string, returning the result from the pool.
- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L14289) — Urlencode a string, as defined in returning the result from a pool.
- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14301) — Decodes html entities or numeric character references in a string.
- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14302) — Convert hex encoding to binary data, and return the results from a pool.
- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L14303) — Unescapes a URL, leaving reserved characters intact, returning the result from a pool.
- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L14380) — Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer
- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L14386) — Decodes html entities or numeric character references in a string.
- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L14387) — Convert hex encoded string to binary data.
- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L14388) — Unescapes a URL, leaving reserved characters intact.

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `text`, `src` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Numeric base, end-of-parse output and permitted bounds. Delim/saveptr/state services separate incremental tokenization operations. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L14171) — Parse a `double` from a string.
- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L14172) — Parse an `int` from a string.
- [`text\sscanf`](../../docs/core_catalog/bindings/text.lm2#L14310) — This works exactly like sscanf() but doesn't require access to a C runtime.
- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L14369) — Parse a `double` from a string.
- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L14373) — This works exactly like strtok_r() but doesn't require access to a C runtime.
- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L14374) — Parse a `long` from a string.
- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L14375) — Parse a `long long` from a string.
- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L14376) — Parse an `unsigned long` from a string.
- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L14377) — Parse an `unsigned long long` from a string.
- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L14432) — This works exactly like vsscanf() but doesn't require access to a C runtime.
- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L14173) — parse a base-10 numeric string into a 64-bit numeric value.
- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L14178) — Parse the C string str into a 32 bit number, and return it in *n.
- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L14179) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L14190) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L14191) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L14370) — Convert a numeric string into an apr_off_t numeric value.
- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L14371) — parse a numeric string into a 64-bit numeric value
- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L14372) — Split a string into separate null-terminated tokens.
- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L4663)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L14263)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L14264)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L14265)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L14266)

### Shortest and precise decimal forms

| Arguments | Meaning and use |
| --- | --- |
| `result`, `d`, `f`, `precision` | The floating-point number and Ryū output buffer. Precision sets decimal digits for fixed/exp variants; shortest variants choose the representation automatically. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L14193)
- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L14194)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14195)
- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L14196)
- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L14197)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14198)
- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L14199)
- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L14200)
- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14201)
- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L14210)
- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L14211)
- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L14212)

<a id="example-capi_03546f11cfae0158"></a>
#### Example: `text\d2s_buffered_n`

Format the double value 1 into scientific shortest-round-trip form.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\ryu\prepared\d2s_buffered_n(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `f` | `1.0` — An exactly representable double value. |
| `result` | A writable native char buffer with at least 25 bytes of capacity. |

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx#L75)

### Formatting into buffers or new strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `text` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | A formatting template and values, or a number with base radix. Buf receives text, strp an allocated string; callback/flush_func receives output chunks and user state. |

- [`text\asprintf`](../../docs/core_catalog/bindings/text.lm2#L14170) — This works exactly like asprintf() but doesn't require access to a C runtime.
- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L10095) — Convert an integer into a string.
- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L14234) — Convert a long long integer into a string.
- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L10097) — Convert a long integer into a string.
- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/text.lm2#L10098) — This works exactly like snprintf() but doesn't require access to a C runtime.
- [`text\swprintf`](../../docs/core_catalog/bindings/text.lm2#L14379) — This works exactly like swprintf() but doesn't require access to a C runtime.
- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L14383) — Convert an unsigned integer into a string.
- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L14384) — Convert an unsigned long long integer into a string.
- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L14385) — Convert an unsigned long integer into a string.
- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L14429) — This works exactly like vasprintf() but doesn't require access to a C runtime.
- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L10132) — This works exactly like vsnprintf() but doesn't require access to a C runtime.
- [`text\vswprintf`](../../docs/core_catalog/bindings/text.lm2#L14433) — This works exactly like vswprintf() but doesn't require access to a C runtime.
- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L14233) — create a string representation of an int, allocated from a pool
- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L14270) — create a string representation of a long, allocated from a pool
- [`text\psprintf`](../../docs/core_catalog/bindings/text.lm2#L14295) — printf-style style printing routine.
- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L14304) — printf-style style printing routine.
- [`text\snprintf`](../../docs/core_catalog/bindings/text.lm2#L14308) — snprintf routine based on apr_vformatter.
- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L14430)
- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L14431) — vsnprintf routine based on apr_vformatter.
- [`text\bprintf`](../../docs/core_catalog/bindings/text.lm2#L14174)
- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14175)
- [`text\fprintf`](../../docs/core_catalog/bindings/text.lm2#L14216)
- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14217)
- [`text\printf`](../../docs/core_catalog/bindings/text.lm2#L14291)
- [`text\printf_err`](../../docs/core_catalog/bindings/text.lm2#L14292)
- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L14293)
- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L14294)
- [`text\gb\snprintf`](../../docs/core_catalog/bindings/text.lm2#L4624)
- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L14309)
- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L14311)
- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/text.lm2#L14312)
- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/text.lm2#L14313)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L14314)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L14315)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L14316)

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8 text, a code point or destination string. Out_codepoint receives a decoded character; replacement supplies a replacement character/string. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L14337)
- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L14389)
- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L14390)
- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L14391)
- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14392)
- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L14393)
- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L14394)
- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L14395)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L14396)
- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L14397)
- [`text\utf8coll`](../../docs/core_catalog/bindings/text.lm2#L14398)
- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L14399)
- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L14400)
- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L14401)
- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L14402)
- [`text\utf8fry`](../../docs/core_catalog/bindings/text.lm2#L14403)
- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L14404)
- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L14405)
- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L14406)
- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L14407)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14408)
- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L14409)
- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L14410)
- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L14411)
- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L14412)
- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L14413)
- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L14414)
- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L14415)
- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L14416)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L14417)
- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L14418)
- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L14419)
- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L14420)
- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14421)
- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L14422)
- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L14423)
- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L14424)
- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L14425)
- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L14426)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L14427)
- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L14428)

<a id="example-capi_53f1a42c1a9d876a"></a>
### Example: `text\utf8codepointsize`

Calculate the three-byte UTF-8 width of Unicode U+20AC, the euro sign.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\utf8\prepared\utf8codepointsize(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_chr` | `8364` — A valid Unicode scalar value U+20AC. |

Conditions of this example:

- Supply a valid scalar value. This width helper is not a standalone validator for negative values, surrogates or values beyond Unicode's maximum.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx#L63)

[All operator groups](../operators.en.md)
