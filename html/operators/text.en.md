# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9531) | Image loading and processing, fonts, geometry and utility containers. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1394) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3361) | Memory, strings, containers, files and system services. |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8036) | Shortest round-trip binary-floating-point conversion plus fixed/exponential formatting. |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9659) | Match a compact subset of regular expressions and report both the match position and length. |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L4245) | Intern byte strings in a shared reference-counted table so equal strings can share identity. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9) | Pool-allocated strings, escaping, splitting and formatting. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8244) | Portable string functions, formatting and UTF-8 conversion. |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L12061) | UTF-8 string helpers distinguish code points from the number of bytes needed to encode them. |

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

- [`text\GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8291) — Get an ASCII string representation for a given SDL_GUID.
- [`text\GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8539) — Report the user's preferred locale.
- [`text\StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8565) — Convert a GUID string into a SDL_GUID structure.
- [`text\sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L8590) — This works exactly like strlen() but doesn't require access to a C runtime.
- [`text\strlwr`](../../docs/core_catalog/bindings/text.lm2#L8595) — Convert a string to lowercase.
- [`text\sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L8489) — This works exactly like strnlen() but doesn't require access to a C runtime.
- [`text\strnstr`](../../docs/core_catalog/bindings/text.lm2#L8455) — Search a string, up to n bytes, for the first instance of a specific substring.
- [`text\strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8632) — Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.
- [`text\sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L8600) — Reverse a string's contents.
- [`text\strupr`](../../docs/core_catalog/bindings/text.lm2#L8605) — Convert a string to uppercase.
- [`text\cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L623) — Parse the C string str into an unsigned 32 bit number, and return it in *n.
- [`text\cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L628) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L602)
- [`text\cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L764) — Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix.
- [`text\filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L693)
- [`text\off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L78) — create a string representation of an apr_off_t, allocated from a pool
- [`text\strfsize`](../../docs/core_catalog/bindings/text.lm2#L30) — Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string.
- [`text\str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3808)
- [`text\str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3819)
- [`text\str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3792)
- [`text\str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3797)
- [`text\str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3596)
- [`text\str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3601)
- [`text\string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3679)
- [`text\string_clear`](../../docs/core_catalog/bindings/text.lm2#L3684)
- [`text\string_free`](../../docs/core_catalog/bindings/text.lm2#L3689)
- [`text\string_length`](../../docs/core_catalog/bindings/text.lm2#L3694)
- [`text\string_make`](../../docs/core_catalog/bindings/text.lm2#L3391)
- [`text\string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3450)
- [`text\string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3368)
- [`text\string_set`](../../docs/core_catalog/bindings/text.lm2#L3402)
- [`text\strlen`](../../docs/core_catalog/bindings/text.lm2#L3776)
- [`text\strnlen`](../../docs/core_catalog/bindings/text.lm2#L3496)
- [`text\strrev`](../../docs/core_catalog/bindings/text.lm2#L3781)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1494)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1509)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1466)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1454)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1520)
- [`text\lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L4265)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L4252)
- [`text\lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L4290) — Destroy an unreffed lwc_string.
- [`text\lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L4295)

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

- [`text\isalnum`](../../docs/core_catalog/bindings/text.lm2#L8665) — Query if a character is alphabetic (a letter) or a number.
- [`text\isalpha`](../../docs/core_catalog/bindings/text.lm2#L8667) — Query if a character is alphabetic (a letter).
- [`text\isblank`](../../docs/core_catalog/bindings/text.lm2#L8669) — Report if a character is blank (a space or tab).
- [`text\iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8671) — Report if a character is a control character.
- [`text\isdigit`](../../docs/core_catalog/bindings/text.lm2#L8673) — Report if a character is a numeric digit.
- [`text\isgraph`](../../docs/core_catalog/bindings/text.lm2#L8675) — Report if a character is any "printable" except space.
- [`text\islower`](../../docs/core_catalog/bindings/text.lm2#L8677) — Report if a character is lower case.
- [`text\isprint`](../../docs/core_catalog/bindings/text.lm2#L8679) — Report if a character is "printable".
- [`text\ispunct`](../../docs/core_catalog/bindings/text.lm2#L8681) — Report if a character is a punctuation mark.
- [`text\isspace`](../../docs/core_catalog/bindings/text.lm2#L8683) — Report if a character is whitespace.
- [`text\isupper`](../../docs/core_catalog/bindings/text.lm2#L8685) — Report if a character is upper case.
- [`text\isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8687) — Report if a character is a hexadecimal digit.
- [`text\strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8550) — Search a UTF-8 string for the first instance of a specific substring, case-insensitively.
- [`text\tolower`](../../docs/core_catalog/bindings/text.lm2#L8689) — Convert low-ASCII English letters to lowercase.
- [`text\toupper`](../../docs/core_catalog/bindings/text.lm2#L8691) — Convert low-ASCII English letters to uppercase.
- [`text\collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L580) — Remove all whitespace from a string
- [`text\str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3766)
- [`text\str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3771)
- [`text\string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3674)
- [`text\string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3379)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1580)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1582)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1584)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1586)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1588)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1590)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1592)
- [`text\lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1594)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1596)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1598)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1600)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1602)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1604)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1606)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1608)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1610)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L4318) — Retrieve a hash value for the caseless content of the string.
- [`text\lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L4329) — Optain a lowercased lwc_string from given lwc_string.

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n`, `maxlen`, `len` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Strings to compare, a searched character or an accepted/rejected character set. Flags selects matching mode; matchlength receives the matched range length. |

- [`text\strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8616) — Compare two null-terminated UTF-8 strings, case-insensitively.
- [`text\strchr`](../../docs/core_catalog/bindings/text.lm2#L8359) — Search a string for the first instance of a specific byte.
- [`text\sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L8621) — Compare two null-terminated UTF-8 strings.
- [`text\strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8467) — Compare two UTF-8 strings, case-insensitively, up to a number of bytes.
- [`text\sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L8472) — Compare two UTF-8 strings up to a number of bytes.
- [`text\strrchr`](../../docs/core_catalog/bindings/text.lm2#L8364) — Search a string for the last instance of a specific byte.
- [`text\strstr`](../../docs/core_catalog/bindings/text.lm2#L8555) — Search a string for the first instance of a specific substring.
- [`text\cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L737) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L274) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L748)
- [`text\cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L753)
- [`text\fnmatch`](../../docs/core_catalog/bindings/text.lm2#L180) — Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH.
- [`text\fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L703) — Determine if the given pattern is a regular expression.
- [`text\match_glob`](../../docs/core_catalog/bindings/text.lm2#L592) — Find all files that match a specified pattern in a directory.
- [`text\strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L542) — Do a natural order comparison of two strings ignoring the case of the strings.
- [`text\strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L547) — Do a natural order comparison of two strings.
- [`text\strcmp`](../../docs/core_catalog/bindings/text.lm2#L3756)
- [`text\string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3659)
- [`text\strncmp`](../../docs/core_catalog/bindings/text.lm2#L3583)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1401)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1406)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1489)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1570)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1442)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1411)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1525)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1559)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L4307) — Check if two interned strings are case-insensitively equal.
- [`text\re_compile`](../../docs/core_catalog/bindings/text.lm2#L9678)
- [`text\re_match`](../../docs/core_catalog/bindings/text.lm2#L9690)
- [`text\re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9667)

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

- [`text\strdup`](../../docs/core_catalog/bindings/text.lm2#L8585) — Allocate a copy of a string.
- [`text\strlcat`](../../docs/core_catalog/bindings/text.lm2#L8304)
- [`text\sdl\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L8309)
- [`text\strndup`](../../docs/core_catalog/bindings/text.lm2#L8484) — Allocate a copy of a string, up to n characters.
- [`text\cpystrn`](../../docs/core_catalog/bindings/text.lm2#L233) — When `dst_size > 0`, copy at most `dst_size - 1` bytes from `src` to `dst`, stopping at the first `NUL`, and NUL-terminate the result. When `dst_size == 0`, write nothing.
- [`text\cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L480) — Like apr_cstr_split(), but append to existing array instead of creating a new one.
- [`text\pmemdup`](../../docs/core_catalog/bindings/text.lm2#L245) — Duplicate a block of memory.
- [`text\pstrcat`](../../docs/core_catalog/bindings/text.lm2#L42) — Concatenate multiple strings, allocating memory out a pool
- [`text\pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L517) — Concatenate multiple strings specified in a writev-style vector
- [`text\pstrdup`](../../docs/core_catalog/bindings/text.lm2#L657) — duplicate a string into memory allocated out of a pool
- [`text\pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L257) — Create a null-terminated string by making a copy of a sequence of characters and appending a null byte
- [`text\pstrndup`](../../docs/core_catalog/bindings/text.lm2#L262) — Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated
- [`text\str_concat`](../../docs/core_catalog/bindings/text.lm2#L3526)
- [`text\strcpy`](../../docs/core_catalog/bindings/text.lm2#L3733)
- [`text\string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3669)
- [`text\string_append`](../../docs/core_catalog/bindings/text.lm2#L3710)
- [`text\string_append_fmt`](../../docs/core_catalog/bindings/text.lm2#L3437)
- [`text\string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3462)
- [`text\string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3424)
- [`text\string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3648)
- [`text\string_trim`](../../docs/core_catalog/bindings/text.lm2#L3413)
- [`text\string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3699)
- [`text\strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3566)
- [`text\strncpy`](../../docs/core_catalog/bindings/text.lm2#L3571)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1504)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1477)
- [`text\lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L4279)

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `input` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `len`, `slen`, `srclen`, `bufsize` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Escaping/parsing output, characters and flags for the selected format. Sep sets the delimiter; token_context/cont retains the position between tokenization calls. |

- [`text\cstr_split`](../../docs/core_catalog/bindings/text.lm2#L194) — Divide input into substrings, interpreting any char from sep as a token separator.
- [`text\cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L726) — Get the next token from *str interpreting any char from sep as a token separator.
- [`text\escape_echo`](../../docs/core_catalog/bindings/text.lm2#L451) — Escape control characters in a string, as performed by the shell's 'echo' command.
- [`text\escape_entity`](../../docs/core_catalog/bindings/text.lm2#L465) — Apply entity encoding to a string.
- [`text\escape_hex`](../../docs/core_catalog/bindings/text.lm2#L395) — Convert binary data to a hex encoding.
- [`text\escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L409) — Apply LDAP escaping to binary data.
- [`text\escape_path`](../../docs/core_catalog/bindings/text.lm2#L437) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808.
- [`text\escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L494) — Escape a path segment, as defined in RFC1808.
- [`text\escape_shell`](../../docs/core_catalog/bindings/text.lm2#L499) — Perform shell escaping on the provided string.
- [`text\escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L504) — Urlencode a string, as defined in
- [`text\getopt`](../../docs/core_catalog/bindings/text.lm2#L641) — Parse the options initialized by apr_getopt_init().
- [`text\getopt_init`](../../docs/core_catalog/bindings/text.lm2#L207) — Initialize the arguments for parsing by apr_getopt().
- [`text\getopt_long`](../../docs/core_catalog/bindings/text.lm2#L646) — Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".
- [`text\password_get`](../../docs/core_catalog/bindings/text.lm2#L715) — Display a prompt and read in the password from stdin.
- [`text\pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L156) — Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool.
- [`text\pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L168) — Apply entity encoding to a string, returning the result from a pool.
- [`text\pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L288) — Convert binary data to a hex encoding, and return the results from a pool.
- [`text\pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L301) — Apply LDAP escaping to binary data, and return the results from a pool.
- [`text\pescape_path`](../../docs/core_catalog/bindings/text.lm2#L144) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.
- [`text\pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L668) — Escape a path segment, as defined in RFC1808, returning the result from a pool.
- [`text\pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L673) — Perform shell escaping on the provided string, returning the result from the pool.
- [`text\pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L678) — Urlencode a string, as defined in returning the result from a pool.
- [`text\punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L683) — Decodes html entities or numeric character references in a string.
- [`text\punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L220) — Convert hex encoding to binary data, and return the results from a pool.
- [`text\punescape_url`](../../docs/core_catalog/bindings/text.lm2#L360) — Unescapes a URL, leaving reserved characters intact, returning the result from a pool.
- [`text\tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L559) — Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer
- [`text\unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L530) — Decodes html entities or numeric character references in a string.
- [`text\unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L423) — Convert hex encoded string to binary data.
- [`text\unescape_url`](../../docs/core_catalog/bindings/text.lm2#L345) — Unescapes a URL, leaving reserved characters intact.

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

| Arguments | Meaning and use |
| --- | --- |
| `str`, `s`, `text`, `src` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `n` | Data length or destination capacity. Byte-string units are bytes; bounded methods stay within the specified limit. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Numeric base, end-of-parse output and permitted bounds. Delim/saveptr/state services separate incremental tokenization operations. |

- [`text\atof`](../../docs/core_catalog/bindings/text.lm2#L8575) — Parse a `double` from a string.
- [`text\atoi`](../../docs/core_catalog/bindings/text.lm2#L8580) — Parse an `int` from a string.
- [`text\sscanf`](../../docs/core_catalog/bindings/text.lm2#L8389) — This works exactly like sscanf() but doesn't require access to a C runtime.
- [`text\strtod`](../../docs/core_catalog/bindings/text.lm2#L8655) — Parse a `double` from a string.
- [`text\strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8644) — This works exactly like strtok_r() but doesn't require access to a C runtime.
- [`text\strtol`](../../docs/core_catalog/bindings/text.lm2#L8402) — Parse a `long` from a string.
- [`text\strtoll`](../../docs/core_catalog/bindings/text.lm2#L8407) — Parse a `long long` from a string.
- [`text\strtoul`](../../docs/core_catalog/bindings/text.lm2#L8412) — Parse an `unsigned long` from a string.
- [`text\strtoull`](../../docs/core_catalog/bindings/text.lm2#L8417) — Parse an `unsigned long long` from a string.
- [`text\vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8442) — This works exactly like vsscanf() but doesn't require access to a C runtime.
- [`text\atoi64`](../../docs/core_catalog/bindings/text.lm2#L569) — parse a base-10 numeric string into a 64-bit numeric value.
- [`text\cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L613) — Parse the C string str into a 32 bit number, and return it in *n.
- [`text\cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L618) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L375) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L380) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\strtoff`](../../docs/core_catalog/bindings/text.lm2#L315) — Convert a numeric string into an apr_off_t numeric value.
- [`text\strtoi64`](../../docs/core_catalog/bindings/text.lm2#L132) — parse a numeric string into a 64-bit numeric value
- [`text\strtok`](../../docs/core_catalog/bindings/text.lm2#L776) — Split a string into separate null-terminated tokens.
- [`text\gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3745)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1536)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1548)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1424)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1429)

### Shortest and precise decimal forms

| Arguments | Meaning and use |
| --- | --- |
| `result`, `d`, `f`, `precision` | The floating-point number and Ryū output buffer. Precision sets decimal digits for fixed/exp variants; shortest variants choose the representation automatically. |

- [`text\d2exp`](../../docs/core_catalog/bindings/text.lm2#L8082)
- [`text\d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8100)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8105)
- [`text\d2fixed`](../../docs/core_catalog/bindings/text.lm2#L8087)
- [`text\d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8110)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8115)
- [`text\d2s`](../../docs/core_catalog/bindings/text.lm2#L8042)
- [`text\d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8065)
- [`text\d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8070)
- [`text\f2s`](../../docs/core_catalog/bindings/text.lm2#L8053)
- [`text\f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8127)
- [`text\f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8132)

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

- [`text\asprintf`](../../docs/core_catalog/bindings/text.lm2#L8377) — This works exactly like asprintf() but doesn't require access to a C runtime.
- [`text\sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L8252) — Convert an integer into a string.
- [`text\lltoa`](../../docs/core_catalog/bindings/text.lm2#L8265) — Convert a long long integer into a string.
- [`text\sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L8278) — Convert a long integer into a string.
- [`text\sdl\snprintf`](../../docs/core_catalog/bindings/text.lm2#L8342) — This works exactly like snprintf() but doesn't require access to a C runtime.
- [`text\swprintf`](../../docs/core_catalog/bindings/text.lm2#L8347) — This works exactly like swprintf() but doesn't require access to a C runtime.
- [`text\uitoa`](../../docs/core_catalog/bindings/text.lm2#L8528) — Convert an unsigned integer into a string.
- [`text\ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8502) — Convert an unsigned long long integer into a string.
- [`text\ultoa`](../../docs/core_catalog/bindings/text.lm2#L8515) — Convert an unsigned long integer into a string.
- [`text\vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8430) — This works exactly like vasprintf() but doesn't require access to a C runtime.
- [`text\sdl\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L8323) — This works exactly like vsnprintf() but doesn't require access to a C runtime.
- [`text\vswprintf`](../../docs/core_catalog/bindings/text.lm2#L8328) — This works exactly like vswprintf() but doesn't require access to a C runtime.
- [`text\itoa`](../../docs/core_catalog/bindings/text.lm2#L54) — create a string representation of an int, allocated from a pool
- [`text\ltoa`](../../docs/core_catalog/bindings/text.lm2#L66) — create a string representation of a long, allocated from a pool
- [`text\psprintf`](../../docs/core_catalog/bindings/text.lm2#L119) — printf-style style printing routine.
- [`text\pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L328) — printf-style style printing routine.
- [`text\snprintf`](../../docs/core_catalog/bindings/text.lm2#L106) — snprintf routine based on apr_vformatter.
- [`text\vformatter`](../../docs/core_catalog/bindings/text.lm2#L18)
- [`text\vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L92) — vsnprintf routine based on apr_vformatter.
- [`text\bprintf`](../../docs/core_catalog/bindings/text.lm2#L3474)
- [`text\bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3626)
- [`text\fprintf`](../../docs/core_catalog/bindings/text.lm2#L3553)
- [`text\fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3614)
- [`text\printf`](../../docs/core_catalog/bindings/text.lm2#L3479)
- [`text\printf_err`](../../docs/core_catalog/bindings/text.lm2#L3484)
- [`text\printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3631)
- [`text\printf_va`](../../docs/core_catalog/bindings/text.lm2#L3636)
- [`text\gb\snprintf`](../../docs/core_catalog/bindings/text.lm2#L3540)
- [`text\snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3510)
- [`text\stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9536)
- [`text\stbsp_snprintf`](../../docs/core_catalog/bindings/text.lm2#L9562)
- [`text\stbsp_sprintf`](../../docs/core_catalog/bindings/text.lm2#L9589)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9576)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9602)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9548)

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

| Arguments | Meaning and use |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Source text or a searched range. Haystack is the text to search; needle/pattern is the substring or pattern to find. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8 text, a code point or destination string. Out_codepoint receives a decoded character; replacement supplies a replacement character/string. |

- [`text\string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3721)
- [`text\utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L12289)
- [`text\utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L12263)
- [`text\utf8cat`](../../docs/core_catalog/bindings/text.lm2#L12247)
- [`text\utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12117)
- [`text\utf8chr`](../../docs/core_catalog/bindings/text.lm2#L12093)
- [`text\utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L12294)
- [`text\utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L12388)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L12331)
- [`text\utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L12210)
- [`text\utf8coll`](../../docs/core_catalog/bindings/text.lm2#L12299)
- [`text\utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L12252)
- [`text\utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L12321)
- [`text\utf8dup`](../../docs/core_catalog/bindings/text.lm2#L12278)
- [`text\utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L12081)
- [`text\utf8fry`](../../docs/core_catalog/bindings/text.lm2#L12336)
- [`text\utf8islower`](../../docs/core_catalog/bindings/text.lm2#L12215)
- [`text\utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L12220)
- [`text\utf8len`](../../docs/core_catalog/bindings/text.lm2#L12341)
- [`text\utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L12346)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12230)
- [`text\utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L12104)
- [`text\utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L12147)
- [`text\utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L12130)
- [`text\utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L12152)
- [`text\utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L12135)
- [`text\utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L12164)
- [`text\utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L12199)
- [`text\utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L12175)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L12180)
- [`text\utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L12185)
- [`text\utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L12377)
- [`text\utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L12068)
- [`text\utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12393)
- [`text\utf8size`](../../docs/core_catalog/bindings/text.lm2#L12351)
- [`text\utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L12356)
- [`text\utf8spn`](../../docs/core_catalog/bindings/text.lm2#L12310)
- [`text\utf8str`](../../docs/core_catalog/bindings/text.lm2#L12268)
- [`text\utf8upr`](../../docs/core_catalog/bindings/text.lm2#L12361)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L12235)
- [`text\utf8valid`](../../docs/core_catalog/bindings/text.lm2#L12366)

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
