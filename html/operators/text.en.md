# Text

Text — the Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c and utf8.h libraries.

[All operator groups](../operators.en.md)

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

- `text\SDL_GUIDToString` — Get an ASCII string representation for a given SDL_GUID.
- `text\SDL_GetPreferredLocales` — Report the user's preferred locale.
- `text\SDL_StringToGUID` — Convert a GUID string into a SDL_GUID structure.
- `text\SDL_strlen` — This works exactly like strlen() but doesn't require access to a C runtime.
- `text\SDL_strlwr` — Convert a string to lowercase.
- `text\SDL_strnlen` — This works exactly like strnlen() but doesn't require access to a C runtime.
- `text\SDL_strnstr` — Search a string, up to n bytes, for the first instance of a specific substring.
- `text\SDL_strpbrk` — Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character.
- `text\SDL_strrev` — Reverse a string's contents.
- `text\SDL_strupr` — Convert a string to uppercase.
- `text\apr_cstr_atoui` — Parse the C string str into an unsigned 32 bit number, and return it in *n.
- `text\apr_cstr_atoui64` — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- `text\apr_cstr_count_newlines`
- `text\apr_cstr_skip_prefix` — Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix.
- `text\apr_filepath_name_get`
- `text\apr_off_t_toa` — create a string representation of an apr_off_t, allocated from a pool
- `text\apr_strfsize` — Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string.
- `text\gb_str_has_prefix`
- `text\gb_str_has_suffix`
- `text\gb_str_to_f32`
- `text\gb_str_to_f64`
- `text\gb_str_to_i64`
- `text\gb_str_to_u64`
- `text\gb_string_capacity`
- `text\gb_string_clear`
- `text\gb_string_free`
- `text\gb_string_length`
- `text\gb_string_make`
- `text\gb_string_make_length`
- `text\gb_string_make_reserve`
- `text\gb_string_set`
- `text\gb_strlen`
- `text\gb_strnlen`
- `text\gb_strrev`
- `text\lmx_ea_strcoll`
- `text\lmx_ea_strlen`
- `text\lmx_ea_strnlen`
- `text\lmx_ea_strnstr`
- `text\lmx_ea_strpbrk`
- `text\lwc_intern_string`
- `text\lwc_iterate_strings`
- `text\lwc_string_destroy` — Destroy an unreffed lwc_string.
- `text\lwc_string_ref`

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

- `text\SDL_isalnum` — Query if a character is alphabetic (a letter) or a number.
- `text\SDL_isalpha` — Query if a character is alphabetic (a letter).
- `text\SDL_isblank` — Report if a character is blank (a space or tab).
- `text\SDL_iscntrl` — Report if a character is a control character.
- `text\SDL_isdigit` — Report if a character is a numeric digit.
- `text\SDL_isgraph` — Report if a character is any "printable" except space.
- `text\SDL_islower` — Report if a character is lower case.
- `text\SDL_isprint` — Report if a character is "printable".
- `text\SDL_ispunct` — Report if a character is a punctuation mark.
- `text\SDL_isspace` — Report if a character is whitespace.
- `text\SDL_isupper` — Report if a character is upper case.
- `text\SDL_isxdigit` — Report if a character is a hexadecimal digit.
- `text\SDL_strcasestr` — Search a UTF-8 string for the first instance of a specific substring, case-insensitively.
- `text\SDL_tolower` — Convert low-ASCII English letters to lowercase.
- `text\SDL_toupper` — Convert low-ASCII English letters to uppercase.
- `text\apr_collapse_spaces` — Remove all whitespace from a string
- `text\gb_str_to_lower`
- `text\gb_str_to_upper`
- `text\gb_string_available_space`
- `text\gb_string_make_space_for`
- `text\lmx_ea_isalnum`
- `text\lmx_ea_isalpha`
- `text\lmx_ea_isascii`
- `text\lmx_ea_isblank`
- `text\lmx_ea_iscntrl`
- `text\lmx_ea_isdigit`
- `text\lmx_ea_isgraph`
- `text\lmx_ea_islower`
- `text\lmx_ea_isprint`
- `text\lmx_ea_ispunct`
- `text\lmx_ea_isspace`
- `text\lmx_ea_isupper`
- `text\lmx_ea_isxdigit`
- `text\lmx_ea_toascii`
- `text\lmx_ea_tolower`
- `text\lmx_ea_toupper`
- `text\lwc_string_caseless_hash_value` — Retrieve a hash value for the caseless content of the string.
- `text\lwc_string_tolower` — Optain a lowercased lwc_string from given lwc_string.

<a id="purpose-comparison"></a>
## Comparison and search

Comparison determines string order; search locates a character or substring. Length-limited variants read a bounded range; choose case-insensitive comparison explicitly.

- `text\SDL_strcasecmp` — Compare two null-terminated UTF-8 strings, case-insensitively.
- `text\SDL_strchr` — Search a string for the first instance of a specific byte.
- `text\SDL_strcmp` — Compare two null-terminated UTF-8 strings.
- `text\SDL_strncasecmp` — Compare two UTF-8 strings, case-insensitively, up to a number of bytes.
- `text\SDL_strncmp` — Compare two UTF-8 strings up to a number of bytes.
- `text\SDL_strrchr` — Search a string for the last instance of a specific byte.
- `text\SDL_strstr` — Search a string for the first instance of a specific substring.
- `text\apr_cstr_casecmp` — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- `text\apr_cstr_casecmpn` — Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent.
- `text\apr_cstr_match_glob_list`
- `text\apr_cstr_match_list`
- `text\apr_fnmatch` — Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH.
- `text\apr_fnmatch_test` — Determine if the given pattern is a regular expression.
- `text\apr_match_glob` — Find all files that match a specified pattern in a directory.
- `text\apr_strnatcasecmp` — Do a natural order comparison of two strings ignoring the case of the strings.
- `text\apr_strnatcmp` — Do a natural order comparison of two strings.
- `text\gb_strcmp`
- `text\gb_string_are_equal`
- `text\gb_strncmp`
- `text\lmx_ea_strchr`
- `text\lmx_ea_strchrnul`
- `text\lmx_ea_strcmp`
- `text\lmx_ea_strcspn`
- `text\lmx_ea_strncmp`
- `text\lmx_ea_strrchr`
- `text\lmx_ea_strspn`
- `text\lmx_ea_strstr`
- `text\lwc_string_caseless_isequal` — Check if two interned strings are case-insensitively equal.
- `text\re_compile`
- `text\re_match`
- `text\re_matchp`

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

- `text\SDL_strdup` — Allocate a copy of a string.
- `text\SDL_strlcat`
- `text\SDL_strlcpy`
- `text\SDL_strndup` — Allocate a copy of a string, up to n characters.
- `text\apr_cpystrn` — When `dst_size > 0`, copy at most `dst_size - 1` bytes from `src` to `dst`, stopping at the first `NUL`, and NUL-terminate the result. When `dst_size == 0`, write nothing.
- `text\apr_cstr_split_append` — Like apr_cstr_split(), but append to existing array instead of creating a new one.
- `text\apr_pmemdup` — Duplicate a block of memory.
- `text\apr_pstrcat` — Concatenate multiple strings, allocating memory out a pool
- `text\apr_pstrcatv` — Concatenate multiple strings specified in a writev-style vector
- `text\apr_pstrdup` — duplicate a string into memory allocated out of a pool
- `text\apr_pstrmemdup` — Create a null-terminated string by making a copy of a sequence of characters and appending a null byte
- `text\apr_pstrndup` — Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated
- `text\gb_str_concat`
- `text\gb_strcpy`
- `text\gb_string_allocation_size`
- `text\gb_string_append`
- `text\gb_string_append_fmt`
- `text\gb_string_append_length`
- `text\gb_string_appendc`
- `text\gb_string_duplicate`
- `text\gb_string_trim`
- `text\gb_string_trim_space`
- `text\gb_strlcpy`
- `text\gb_strncpy`
- `text\lmx_ea_strdup`
- `text\lmx_ea_strndup`
- `text\lwc_intern_substring`

<a id="purpose-tokenization"></a>
## Splitting and parsing

Splitting extracts parts separated by delimiters. Escaping prepares text for a specific format—URI, XML, shell or LDAP—so choose rules for its destination.

- `text\apr_cstr_split` — Divide input into substrings, interpreting any char from sep as a token separator.
- `text\apr_cstr_tokenize` — Get the next token from *str interpreting any char from sep as a token separator.
- `text\apr_escape_echo` — Escape control characters in a string, as performed by the shell's 'echo' command.
- `text\apr_escape_entity` — Apply entity encoding to a string.
- `text\apr_escape_hex` — Convert binary data to a hex encoding.
- `text\apr_escape_ldap` — Apply LDAP escaping to binary data.
- `text\apr_escape_path` — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808.
- `text\apr_escape_path_segment` — Escape a path segment, as defined in RFC1808.
- `text\apr_escape_shell` — Perform shell escaping on the provided string.
- `text\apr_escape_urlencoded` — Urlencode a string, as defined in
- `text\apr_getopt` — Parse the options initialized by apr_getopt_init().
- `text\apr_getopt_init` — Initialize the arguments for parsing by apr_getopt().
- `text\apr_getopt_long` — Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".
- `text\apr_password_get` — Display a prompt and read in the password from stdin.
- `text\apr_pescape_echo` — Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool.
- `text\apr_pescape_entity` — Apply entity encoding to a string, returning the result from a pool.
- `text\apr_pescape_hex` — Convert binary data to a hex encoding, and return the results from a pool.
- `text\apr_pescape_ldap` — Apply LDAP escaping to binary data, and return the results from a pool.
- `text\apr_pescape_path` — Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.
- `text\apr_pescape_path_segment` — Escape a path segment, as defined in RFC1808, returning the result from a pool.
- `text\apr_pescape_shell` — Perform shell escaping on the provided string, returning the result from the pool.
- `text\apr_pescape_urlencoded` — Urlencode a string, as defined in returning the result from a pool.
- `text\apr_punescape_entity` — Decodes html entities or numeric character references in a string.
- `text\apr_punescape_hex` — Convert hex encoding to binary data, and return the results from a pool.
- `text\apr_punescape_url` — Unescapes a URL, leaving reserved characters intact, returning the result from a pool.
- `text\apr_tokenize_to_argv` — Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer
- `text\apr_unescape_entity` — Decodes html entities or numeric character references in a string.
- `text\apr_unescape_hex` — Convert hex encoded string to binary data.
- `text\apr_unescape_url` — Unescapes a URL, leaving reserved characters intact.

<a id="purpose-format"></a>
## Formatting and numeric conversion

Numbers can be formatted or parsed with a chosen base and format. Ryū supports the shortest representation that recovers the original floating-point value, as well as fixed-precision variants. The interface specifies result length and NUL termination.

### Parsing numbers

- `text\SDL_atof` — Parse a `double` from a string.
- `text\SDL_atoi` — Parse an `int` from a string.
- `text\SDL_sscanf` — This works exactly like sscanf() but doesn't require access to a C runtime.
- `text\SDL_strtod` — Parse a `double` from a string.
- `text\SDL_strtok_r` — This works exactly like strtok_r() but doesn't require access to a C runtime.
- `text\SDL_strtol` — Parse a `long` from a string.
- `text\SDL_strtoll` — Parse a `long long` from a string.
- `text\SDL_strtoul` — Parse an `unsigned long` from a string.
- `text\SDL_strtoull` — Parse an `unsigned long long` from a string.
- `text\SDL_vsscanf` — This works exactly like vsscanf() but doesn't require access to a C runtime.
- `text\apr_atoi64` — parse a base-10 numeric string into a 64-bit numeric value.
- `text\apr_cstr_atoi` — Parse the C string str into a 32 bit number, and return it in *n.
- `text\apr_cstr_atoi64` — Parse the C string str into a 64 bit number, and return it in *n.
- `text\apr_cstr_strtoi64` — Parse the C string str into a 64 bit number, and return it in *n.
- `text\apr_cstr_strtoui64` — Parse the C string str into an unsigned 64 bit number, and return it in *n.
- `text\apr_strtoff` — Convert a numeric string into an apr_off_t numeric value.
- `text\apr_strtoi64` — parse a numeric string into a 64-bit numeric value
- `text\apr_strtok` — Split a string into separate null-terminated tokens.
- `text\gb_strtok`
- `text\lmx_ea_strtok`
- `text\lmx_ea_strtok_r`
- `text\lmx_ea_strtoll`
- `text\lmx_ea_strtoull`

### Shortest and precise decimal forms

- `text\d2exp`
- `text\d2exp_buffered`
- `text\d2exp_buffered_n`
- `text\d2fixed`
- `text\d2fixed_buffered`
- `text\d2fixed_buffered_n`
- `text\d2s`
- `text\d2s_buffered`
- `text\d2s_buffered_n`
- `text\f2s`
- `text\f2s_buffered`
- `text\f2s_buffered_n`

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

- `text\SDL_asprintf` — This works exactly like asprintf() but doesn't require access to a C runtime.
- `text\SDL_itoa` — Convert an integer into a string.
- `text\SDL_lltoa` — Convert a long long integer into a string.
- `text\SDL_ltoa` — Convert a long integer into a string.
- `text\SDL_snprintf` — This works exactly like snprintf() but doesn't require access to a C runtime.
- `text\SDL_swprintf` — This works exactly like swprintf() but doesn't require access to a C runtime.
- `text\SDL_uitoa` — Convert an unsigned integer into a string.
- `text\SDL_ulltoa` — Convert an unsigned long long integer into a string.
- `text\SDL_ultoa` — Convert an unsigned long integer into a string.
- `text\SDL_vasprintf` — This works exactly like vasprintf() but doesn't require access to a C runtime.
- `text\SDL_vsnprintf` — This works exactly like vsnprintf() but doesn't require access to a C runtime.
- `text\SDL_vswprintf` — This works exactly like vswprintf() but doesn't require access to a C runtime.
- `text\apr_itoa` — create a string representation of an int, allocated from a pool
- `text\apr_ltoa` — create a string representation of a long, allocated from a pool
- `text\apr_psprintf` — printf-style style printing routine.
- `text\apr_pvsprintf` — printf-style style printing routine.
- `text\apr_snprintf` — snprintf routine based on apr_vformatter.
- `text\apr_vformatter`
- `text\apr_vsnprintf` — vsnprintf routine based on apr_vformatter.
- `text\gb_bprintf`
- `text\gb_bprintf_va`
- `text\gb_fprintf`
- `text\gb_fprintf_va`
- `text\gb_printf`
- `text\gb_printf_err`
- `text\gb_printf_err_va`
- `text\gb_printf_va`
- `text\gb_snprintf`
- `text\gb_snprintf_va`
- `text\stbsp_set_separators`
- `text\stbsp_snprintf`
- `text\stbsp_sprintf`
- `text\stbsp_vsnprintf`
- `text\stbsp_vsprintf`
- `text\stbsp_vsprintfcb`

<a id="purpose-encoding"></a>
## Encodings and Unicode

UTF-8 represents a code point with one or more bytes. Iteration, length and copying distinguish these units; check available byte capacity before modifying a string.

- `text\gb_string_append_rune`
- `text\utf8casecmp`
- `text\utf8casestr`
- `text\utf8cat`
- `text\utf8catcodepoint`
- `text\utf8chr`
- `text\utf8cmp`
- `text\utf8codepoint`
- `text\utf8codepointcalcsize`
- `text\utf8codepointsize`
- `text\utf8coll`
- `text\utf8cpy`
- `text\utf8cspn`
- `text\utf8dup`
- `text\utf8dup_ex`
- `text\utf8fry`
- `text\utf8islower`
- `text\utf8isupper`
- `text\utf8len`
- `text\utf8lwr`
- `text\utf8lwrcodepoint`
- `text\utf8makevalid`
- `text\utf8ncasecmp`
- `text\utf8ncat`
- `text\utf8ncmp`
- `text\utf8ncpy`
- `text\utf8ndup`
- `text\utf8ndup_ex`
- `text\utf8nlen`
- `text\utf8nsize_lazy`
- `text\utf8nvalid`
- `text\utf8pbrk`
- `text\utf8rchr`
- `text\utf8rcodepoint`
- `text\utf8size`
- `text\utf8size_lazy`
- `text\utf8spn`
- `text\utf8str`
- `text\utf8upr`
- `text\utf8uprcodepoint`
- `text\utf8valid`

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
