# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

Group: `text`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Ryū | [Help](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) | [Adapters](../../docs/core_catalog/bindings/core_helpers_ryu.lm3) | [Catalog](../../docs/core_catalog/catalog/core_helpers_ryu.lmx) |
| tiny-regex-c | [Help](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx) |
| LibWapcaplet | [Help](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3) | [Catalog](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| utf8.h | [Help](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_paths_utf8.lm3) | [Catalog](../../docs/core_catalog/catalog/text_paths_utf8.lmx) |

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

- [`text\SDL_GUIDToString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4967) — Get an ASCII string representation for a given SDL_GUID.
- [`text\SDL_GetPreferredLocales`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5261) — Report the user's preferred locale.
- [`text\SDL_StringToGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6046) — Convert a GUID string into a SDL_GUID structure.
- [`text\SDL_strlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6357) — This works exactly like strlen() but doesn't require access to a C runtime.
- [`text\SDL_strlwr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6358) — Convert a string to lowercase.
- [`text\SDL_strnlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6362) — This works exactly like strnlen() but doesn't require access to a C runtime.
- [`text\SDL_strnstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6363) — Search a string, up to n bytes, for the first instance of a specific substring.
- [`text\SDL_strpbrk`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6364) — Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.
- [`text\SDL_strrev`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6366) — Reverse a string's contents.
- [`text\SDL_strupr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6376) — Convert a string to uppercase.
- [`text\apr_cstr_atoui`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L293) — Parse the C string str into an unsigned 32 bit number, and return it in *n.
- [`text\apr_cstr_atoui64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L294) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\apr_cstr_count_newlines`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L297)
- [`text\apr_cstr_skip_prefix`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L301) — Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix.
- [`text\apr_filepath_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L400)
- [`text\apr_off_t_toa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L487) — create a string representation of an apr_off_t, allocated from a pool
- [`text\apr_strfsize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L763) — Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string.
- [`text\gb_str_has_prefix`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L621)
- [`text\gb_str_has_suffix`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L622)
- [`text\gb_str_to_f32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L623)
- [`text\gb_str_to_f64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L624)
- [`text\gb_str_to_i64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L625)
- [`text\gb_str_to_u64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L627)
- [`text\gb_string_capacity`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L639)
- [`text\gb_string_clear`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L640)
- [`text\gb_string_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L642)
- [`text\gb_string_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L643)
- [`text\gb_string_make`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L644)
- [`text\gb_string_make_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L645)
- [`text\gb_string_make_reserve`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L646)
- [`text\gb_string_set`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L648)
- [`text\gb_strlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L652)
- [`text\gb_strnlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L655)
- [`text\gb_strrev`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L656)
- [`text\lmx_ea_strcoll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L101)
- [`text\lmx_ea_strlen`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L104)
- [`text\lmx_ea_strnlen`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L107)
- [`text\lmx_ea_strnstr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L108)
- [`text\lmx_ea_strpbrk`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L109)
- [`text\lwc_intern_string`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L44)
- [`text\lwc_iterate_strings`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L46)
- [`text\lwc_string_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L52) — Destroy an unreffed lwc_string.
- [`text\lwc_string_ref`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L57)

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

[Example and result check](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx)

<a id="purpose-classification"></a>
## Character classes and case

- [`text\SDL_isalnum`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6272) — Query if a character is alphabetic (a letter) or a number.
- [`text\SDL_isalpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6273) — Query if a character is alphabetic (a letter).
- [`text\SDL_isblank`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6274) — Report if a character is blank (a space or tab).
- [`text\SDL_iscntrl`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6275) — Report if a character is a control character.
- [`text\SDL_isdigit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6276) — Report if a character is a numeric digit.
- [`text\SDL_isgraph`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6277) — Report if a character is any "printable" except space.
- [`text\SDL_islower`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6280) — Report if a character is lower case.
- [`text\SDL_isprint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6283) — Report if a character is "printable".
- [`text\SDL_ispunct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6284) — Report if a character is a punctuation mark.
- [`text\SDL_isspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6285) — Report if a character is whitespace.
- [`text\SDL_isupper`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6286) — Report if a character is upper case.
- [`text\SDL_isxdigit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6287) — Report if a character is a hexadecimal digit.
- [`text\SDL_strcasestr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6348) — Search a UTF-8 string for the first instance of a specific substring, case-insensitively.
- [`text\SDL_tolower`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6380) — Convert low-ASCII English letters to lowercase.
- [`text\SDL_toupper`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6381) — Convert low-ASCII English letters to uppercase.
- [`text\apr_collapse_spaces`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L285) — Remove all whitespace from a string
- [`text\gb_str_to_lower`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L626)
- [`text\gb_str_to_upper`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L628)
- [`text\gb_string_available_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L638)
- [`text\gb_string_make_space_for`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L647)
- [`text\lmx_ea_isalnum`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L57)
- [`text\lmx_ea_isalpha`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L58)
- [`text\lmx_ea_isascii`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L59)
- [`text\lmx_ea_isblank`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L60)
- [`text\lmx_ea_iscntrl`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L61)
- [`text\lmx_ea_isdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L62)
- [`text\lmx_ea_isgraph`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L63)
- [`text\lmx_ea_islower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L64)
- [`text\lmx_ea_isprint`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L65)
- [`text\lmx_ea_ispunct`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L66)
- [`text\lmx_ea_isspace`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L67)
- [`text\lmx_ea_isupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L68)
- [`text\lmx_ea_isxdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L81)
- [`text\lmx_ea_toascii`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L117)
- [`text\lmx_ea_tolower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L118)
- [`text\lmx_ea_toupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L119)
- [`text\lwc_string_caseless_hash_value`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L48) — Retrieve a hash value for the caseless content of the string.
- [`text\lwc_string_tolower`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L58) — Optain a lowercased lwc_string from given lwc_string.

<a id="purpose-comparison"></a>
## Comparison and search

- [`text\SDL_strcasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6347) — Compare two null-terminated UTF-8 strings, case-insensitively.
- [`text\SDL_strchr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6349) — Search a string for the first instance of a specific byte.
- [`text\SDL_strcmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6350) — Compare two null-terminated UTF-8 strings.
- [`text\SDL_strncasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6359) — Compare two UTF-8 strings, case-insensitively, up to a number of bytes.
- [`text\SDL_strncmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6360) — Compare two UTF-8 strings up to a number of bytes.
- [`text\SDL_strrchr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6365) — Search a string for the last instance of a specific byte.
- [`text\SDL_strstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6367) — Search a string for the first instance of a specific substring.
- [`text\apr_cstr_casecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L295) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\apr_cstr_casecmpn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L296) — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- [`text\apr_cstr_match_glob_list`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L299)
- [`text\apr_cstr_match_list`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L300)
- [`text\apr_fnmatch`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L403) — Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH.
- [`text\apr_fnmatch_test`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L404) — Determine if the given pattern is a regular expression.
- [`text\apr_match_glob`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L477) — Find all files that match a specified pattern in a directory.
- [`text\apr_strnatcasecmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L765) — Do a natural order comparison of two strings ignoring the case of the strings.
- [`text\apr_strnatcmp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L766) — Do a natural order comparison of two strings.
- [`text\gb_strcmp`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L629)
- [`text\gb_string_are_equal`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L637)
- [`text\gb_strncmp`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L653)
- [`text\lmx_ea_strchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L98)
- [`text\lmx_ea_strchrnul`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L99)
- [`text\lmx_ea_strcmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L100)
- [`text\lmx_ea_strcspn`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L102)
- [`text\lmx_ea_strncmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L105)
- [`text\lmx_ea_strrchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L110)
- [`text\lmx_ea_strspn`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L111)
- [`text\lmx_ea_strstr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L112)
- [`text\lwc_string_caseless_isequal`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L50) — Check if two interned strings are case-insensitively equal.
- [`text\re_compile`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L41)
- [`text\re_match`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L42)
- [`text\re_matchp`](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx#L43)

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

[Example and result check](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx)

<a id="purpose-editing"></a>
## Copying, joining and editing

- [`text\SDL_strdup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6352) — Allocate a copy of a string.
- [`text\SDL_strlcat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6354)
- [`text\SDL_strlcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6356)
- [`text\SDL_strndup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6361) — Allocate a copy of a string, up to n characters.
- [`text\apr_cpystrn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L286) — When `dst_size > 0`, copy at most `dst_size - 1` bytes from `src` to `dst`, stopping at the first `NUL`, and NUL-terminate the result. When `dst_size == 0`, write nothing.
- [`text\apr_cstr_split_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L303) — Like apr_cstr_split(), but append to existing array instead of creating a new one.
- [`text\apr_pmemdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L549) — Duplicate a block of memory.
- [`text\apr_pstrcat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L653) — Concatenate multiple strings, allocating memory out a pool
- [`text\apr_pstrcatv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L654) — Concatenate multiple strings specified in a writev-style vector
- [`text\apr_pstrdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L655) — duplicate a string into memory allocated out of a pool
- [`text\apr_pstrmemdup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L656) — Create a null-terminated string by making a copy of a sequence of characters and appending a null byte
- [`text\apr_pstrndup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L657) — Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated
- [`text\gb_str_concat`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L620)
- [`text\gb_strcpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L630)
- [`text\gb_string_allocation_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L631)
- [`text\gb_string_append`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L632)
- [`text\gb_string_append_fmt`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L633)
- [`text\gb_string_append_length`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L634)
- [`text\gb_string_appendc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L636)
- [`text\gb_string_duplicate`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L641)
- [`text\gb_string_trim`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L649)
- [`text\gb_string_trim_space`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L650)
- [`text\gb_strlcpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L651)
- [`text\gb_strncpy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L654)
- [`text\lmx_ea_strdup`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L103)
- [`text\lmx_ea_strndup`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L106)
- [`text\lwc_intern_substring`](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx#L45)

<a id="purpose-tokenization"></a>
## Splitting and parsing

- [`text\apr_cstr_split`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L302) — Divide input into substrings, interpreting any char from sep as a token separator.
- [`text\apr_cstr_tokenize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L306) — Get the next token from *str interpreting any char from sep as a token separator.
- [`text\apr_escape_echo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L334) — Escape control characters in a string, as performed by the shell's 'echo' command.
- [`text\apr_escape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L335) — Apply entity encoding to a string.
- [`text\apr_escape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L336) — Convert binary data to a hex encoding.
- [`text\apr_escape_ldap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L337) — Apply LDAP escaping to binary data.
- [`text\apr_escape_path`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L338) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808.
- [`text\apr_escape_path_segment`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L339) — Escape a path segment, as defined in RFC1808.
- [`text\apr_escape_shell`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L340) — Perform shell escaping on the provided string.
- [`text\apr_escape_urlencoded`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L341) — Urlencode a string, as defined in
- [`text\apr_getopt`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L410) — Parse the options initialized by apr_getopt_init().
- [`text\apr_getopt_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L412) — Initialize the arguments for parsing by apr_getopt().
- [`text\apr_getopt_long`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L413) — Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".
- [`text\apr_password_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L524) — Display a prompt and read in the password from stdin.
- [`text\apr_pescape_echo`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L541) — Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool.
- [`text\apr_pescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L542) — Apply entity encoding to a string, returning the result from a pool.
- [`text\apr_pescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L543) — Convert binary data to a hex encoding, and return the results from a pool.
- [`text\apr_pescape_ldap`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L544) — Apply LDAP escaping to binary data, and return the results from a pool.
- [`text\apr_pescape_path`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L545) — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.
- [`text\apr_pescape_path_segment`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L546) — Escape a path segment, as defined in RFC1808, returning the result from a pool.
- [`text\apr_pescape_shell`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L547) — Perform shell escaping on the provided string, returning the result from the pool.
- [`text\apr_pescape_urlencoded`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L548) — Urlencode a string, as defined in returning the result from a pool.
- [`text\apr_punescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L658) — Decodes html entities or numeric character references in a string.
- [`text\apr_punescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L659) — Convert hex encoding to binary data, and return the results from a pool.
- [`text\apr_punescape_url`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L660) — Unescapes a URL, leaving reserved characters intact, returning the result from a pool.
- [`text\apr_tokenize_to_argv`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L848) — Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer
- [`text\apr_unescape_entity`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L857) — Decodes html entities or numeric character references in a string.
- [`text\apr_unescape_hex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L858) — Convert hex encoded string to binary data.
- [`text\apr_unescape_url`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L859) — Unescapes a URL, leaving reserved characters intact.

<a id="purpose-format"></a>
## Formatting and numeric conversion

- [`text\SDL_asprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6196) — This works exactly like asprintf() but doesn't require access to a C runtime.
- [`text\SDL_atof`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6205) — Parse a `double` from a string.
- [`text\SDL_atoi`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6206) — Parse an `int` from a string.
- [`text\SDL_itoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6288) — Convert an integer into a string.
- [`text\SDL_lltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6289) — Convert a long long integer into a string.
- [`text\SDL_ltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6296) — Convert a long integer into a string.
- [`text\SDL_snprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6339) — This works exactly like snprintf() but doesn't require access to a C runtime.
- [`text\SDL_sscanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6343) — This works exactly like sscanf() but doesn't require access to a C runtime.
- [`text\SDL_strtod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6368) — Parse a `double` from a string.
- [`text\SDL_strtok_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6370) — This works exactly like strtok_r() but doesn't require access to a C runtime.
- [`text\SDL_strtol`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6372) — Parse a `long` from a string.
- [`text\SDL_strtoll`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6373) — Parse a `long long` from a string.
- [`text\SDL_strtoul`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6374) — Parse an `unsigned long` from a string.
- [`text\SDL_strtoull`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6375) — Parse an `unsigned long long` from a string.
- [`text\SDL_swprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6377) — This works exactly like swprintf() but doesn't require access to a C runtime.
- [`text\SDL_uitoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6384) — Convert an unsigned integer into a string.
- [`text\SDL_ulltoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6385) — Convert an unsigned long long integer into a string.
- [`text\SDL_ultoa`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6386) — Convert an unsigned long integer into a string.
- [`text\SDL_vasprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6391) — This works exactly like vasprintf() but doesn't require access to a C runtime.
- [`text\SDL_vsnprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6392) — This works exactly like vsnprintf() but doesn't require access to a C runtime.
- [`text\SDL_vsscanf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6393) — This works exactly like vsscanf() but doesn't require access to a C runtime.
- [`text\SDL_vswprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6394) — This works exactly like vswprintf() but doesn't require access to a C runtime.
- [`text\apr_atoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L264) — parse a base-10 numeric string into a 64-bit numeric value.
- [`text\apr_cstr_atoi`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L291) — Parse the C string str into a 32 bit number, and return it in *n.
- [`text\apr_cstr_atoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L292) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\apr_cstr_strtoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L304) — Parse the C string str into a 64 bit number, and return it in *n.
- [`text\apr_cstr_strtoui64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L305) — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- [`text\apr_itoa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L474) — create a string representation of an int, allocated from a pool
- [`text\apr_ltoa`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L476) — create a string representation of a long, allocated from a pool
- [`text\apr_psprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L652) — printf-style style printing routine.
- [`text\apr_pvsprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L661) — printf-style style printing routine.
- [`text\apr_snprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L727) — snprintf routine based on apr_vformatter.
- [`text\apr_strtoff`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L767) — Convert a numeric string into an apr_off_t numeric value.
- [`text\apr_strtoi64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L768) — parse a numeric string into a 64-bit numeric value
- [`text\apr_strtok`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L769) — Split a string into separate null-terminated tokens.
- [`text\apr_vformatter`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L862)
- [`text\apr_vsnprintf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L863) — vsnprintf routine based on apr_vformatter.
- [`text\d2exp`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L41)
- [`text\d2exp_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L42)
- [`text\d2exp_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L43)
- [`text\d2fixed`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L44)
- [`text\d2fixed_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L45)
- [`text\d2fixed_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L46)
- [`text\d2s`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L47)
- [`text\d2s_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L48)
- [`text\d2s_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L49)
- [`text\f2s`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L50)
- [`text\f2s_buffered`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L51)
- [`text\f2s_buffered_n`](../../docs/core_catalog/catalog/core_helpers_ryu.lmx#L52)
- [`text\gb_bprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L424)
- [`text\gb_bprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L425)
- [`text\gb_fprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L492)
- [`text\gb_fprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L493)
- [`text\gb_printf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L578)
- [`text\gb_printf_err`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L579)
- [`text\gb_printf_err_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L580)
- [`text\gb_printf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L581)
- [`text\gb_snprintf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L615)
- [`text\gb_snprintf_va`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L616)
- [`text\gb_strtok`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L657)
- [`text\lmx_ea_strtok`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L113)
- [`text\lmx_ea_strtok_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L114)
- [`text\lmx_ea_strtoll`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L115)
- [`text\lmx_ea_strtoull`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L116)
- [`text\stbsp_set_separators`](../../docs/core_catalog/catalog/base_stb.lmx#L1499)
- [`text\stbsp_snprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1500)
- [`text\stbsp_sprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1501)
- [`text\stbsp_vsnprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1502)
- [`text\stbsp_vsprintf`](../../docs/core_catalog/catalog/base_stb.lmx#L1503)
- [`text\stbsp_vsprintfcb`](../../docs/core_catalog/catalog/base_stb.lmx#L1504)

<a id="example-capi_03546f11cfae0158"></a>
### Example: `text\d2s_buffered_n`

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

[Example and result check](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx)

<a id="purpose-encoding"></a>
## Encodings and Unicode

- [`text\gb_string_append_rune`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L635)
- [`text\utf8casecmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L46)
- [`text\utf8casestr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L47)
- [`text\utf8cat`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L48)
- [`text\utf8catcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L49)
- [`text\utf8chr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L50)
- [`text\utf8cmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L51)
- [`text\utf8codepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L52)
- [`text\utf8codepointcalcsize`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L53)
- [`text\utf8codepointsize`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L54)
- [`text\utf8coll`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L55)
- [`text\utf8cpy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L56)
- [`text\utf8cspn`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L57)
- [`text\utf8dup`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L58)
- [`text\utf8dup_ex`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L59)
- [`text\utf8fry`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L60)
- [`text\utf8islower`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L61)
- [`text\utf8isupper`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L62)
- [`text\utf8len`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L63)
- [`text\utf8lwr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L64)
- [`text\utf8lwrcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L65)
- [`text\utf8makevalid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L66)
- [`text\utf8ncasecmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L67)
- [`text\utf8ncat`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L68)
- [`text\utf8ncmp`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L69)
- [`text\utf8ncpy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L70)
- [`text\utf8ndup`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L71)
- [`text\utf8ndup_ex`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L72)
- [`text\utf8nlen`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L73)
- [`text\utf8nsize_lazy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L74)
- [`text\utf8nvalid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L75)
- [`text\utf8pbrk`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L76)
- [`text\utf8rchr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L77)
- [`text\utf8rcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L78)
- [`text\utf8size`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L79)
- [`text\utf8size_lazy`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L80)
- [`text\utf8spn`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L81)
- [`text\utf8str`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L82)
- [`text\utf8upr`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L83)
- [`text\utf8uprcodepoint`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L84)
- [`text\utf8valid`](../../docs/core_catalog/catalog/text_paths_utf8.lmx#L85)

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

[Example and result check](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx)

[All operator groups](../operators.en.md)
