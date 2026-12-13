# text_hash_extra:isocline — method reference

Pinned source version: `1.1.0`. License: MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive.

<a id="example"></a>
## LMX example · `ic_char_is_digit`

Pass a single ASCII byte containing `7` to Isocline. Test whether it is a digit.

```lm2
IsDigit:
    const: @char: text
    return: native_bool
    run:
        long: length := 1
        return: ui\terminal\isocline\ic_char_is_digit(text length)
```

The result is true. Subtracting the code of character `0` would give numeric value 7.

[`ic_char_is_digit`](#method-capi_431c8368cb0a34c1)

## Practical examples

- [Move through UTF-8 characters](#scenario-more_systems_isocline_utf8_positions)

## Function examples

[`ic_char_is_white`](#worked-capi_d8ef1e0e6a226db6) · [`ic_enable_color`](#worked-capi_24d07236d0cdd56d) · [`ic_enable_hint`](#worked-capi_2322d43fc14d4e73) · [`ic_enable_history_duplicates`](#worked-capi_a2e86ada4ec39d1c)

[`ic_free`](#worked-capi_687bed36b02f2175) · [`ic_has_completions`](#worked-capi_997c2493e3e5d4c7) · [`ic_malloc`](#worked-capi_5e2f6139bac65a1b) · [`ic_prev_char`](#worked-capi_7bf81d9788fd6f6e)

[`ic_println`](#worked-capi_8622c71372dcb45a) · [`ic_readline`](#worked-capi_209ce23533dedb8d) · [`ic_stop_completing`](#worked-capi_5c9430ea973b3a65) · [`ic_style_close`](#worked-capi_38e0ba10921e93bd)

[`ic_style_open`](#worked-capi_b111cd99f579832a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_21b85d747195a51c"></a>
## `ic_add_completion`

In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const: @char` | Replacement text inserted when the user accepts this completion. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )
```

**Native result:** `bool`.

**Call shape [`ic_add_completion`](../ui.lm2#L11667):**

```lm2
ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
```

<details>
<summary>Details from the library documentation</summary>

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

</details>

**C implementation:** [completions.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-274)

Source: [isocline.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-175) · [LMX adapter: ui.lm2:11657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11657) · [isocline.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-180) · [LMX adapter: ui.lm2:11657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11657)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:180 (isocline: ic_add_completion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-180) · [LMX adapter: ui.lm2:11657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11657)


<a id="method-capi_786036d83e0e4089"></a>
## `ic_add_completion_ex`

In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const: @char` | Replacement text inserted when the user accepts this completion. † |
| `display` | `const: @char` | Optional menu label shown instead of the literal completion text. † |
| `help` | `const: @char` | Explanatory help displayed alongside the completion candidate. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )
```

**Native result:** `bool`.

**Call shape [`ic_add_completion_ex`](../ui.lm2#L11706):**

```lm2
ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
```

<details>
<summary>Details from the library documentation</summary>

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

</details>

**C implementation:** [completions.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-278)

Source: [isocline.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-182) · [LMX adapter: ui.lm2:11693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11693) · [isocline.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-189) · [LMX adapter: ui.lm2:11693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11693)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:189 (isocline: ic_add_completion_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-189) · [LMX adapter: ui.lm2:11693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11693)


<a id="method-capi_9e8bb2abb1549007"></a>
## `ic_add_completion_prim`

Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const: @char` | Replacement text inserted when the user accepts this completion. † |
| `display` | `const: @char` | Optional menu label shown instead of the literal completion text. † |
| `help` | `const: @char` | Explanatory help displayed alongside the completion candidate. † |
| `delete_before` | `long` | Number of input bytes before the cursor replaced by the completion. † |
| `delete_after` | `long` | Number of input bytes after the cursor replaced by the completion. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )
```

**Native result:** `bool`.

**Call shape [`ic_add_completion_prim`](../ui.lm2#L11728):**

```lm2
ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
```

<details>
<summary>Details from the library documentation</summary>

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

</details>

**C implementation:** [completions.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-282)

Source: [isocline.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-427) · [LMX adapter: ui.lm2:11711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11711) · [isocline.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-436) · [LMX adapter: ui.lm2:11711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11711)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:436 (isocline: ic_add_completion_prim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-436) · [LMX adapter: ui.lm2:11711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11711)


<a id="method-capi_74fe044a4c08fee3"></a>
## `ic_add_completions`

In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const: @char` | Input prefix for which matching completion candidates are requested. † |
| `completions` | `const: @@char` | Zero-terminated array of candidate completion strings. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completions ( ic_completion_env_t * cenv , const char * prefix , const char * * completions )
```

**Native result:** `bool`.

**Call shape [`ic_add_completions`](../ui.lm2#L11746):**

```lm2
ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
```

<details>
<summary>Details from the library documentation</summary>

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

-------------------------------------------------------------
Completer functions
-------------------------------------------------------------

</details>

**C implementation:** [completions.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-265)

Source: [completions.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-261) · [isocline.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-191) · [LMX adapter: ui.lm2:11733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11733) · [isocline.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-197) · [LMX adapter: ui.lm2:11733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11733)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:197 (isocline: ic_add_completions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-197) · [LMX adapter: ui.lm2:11733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11733)


<a id="method-capi_f93fe91368a8df4e"></a>
## `ic_async_stop`

------------------------------------------------------------- Interface -------------------------------------------------------------

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
bool ic_async_stop ( void )
```

**Native result:** `bool`.

**Call shape [`ic_async_stop`](../ui.lm2#L11995):**

```lm2
ui\terminal\isocline\ic_async_stop()
```

**C implementation:** [isocline.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-153)

Source: [isocline.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-149) · [isocline.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-595) · [LMX adapter: ui.lm2:11988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11988)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:595 (isocline: ic_async_stop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-595) · [LMX adapter: ui.lm2:11988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11988)


<a id="method-capi_431c8368cb0a34c1"></a>
## `ic_char_is_digit`

Convenience: character class for digits (`[0-9]`).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_digit ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_digit`](../ui.lm2#L11443):**

```lm2
ui\terminal\isocline\ic_char_is_digit(input_s input_len)
```

**C implementation:** [stringbuf.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-977)

Source: [stringbuf.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-976) · [isocline.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-479) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-480) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:480 (isocline: ic_char_is_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-480) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_4f68658d91d0157b"></a>
## `ic_char_is_filename_letter`

Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_filename_letter ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_filename_letter`](../ui.lm2#L11450):**

```lm2
ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

Convenience: character class for filename letters (`[^ \t\r\n`@$><=;|&{(]`).

</details>

**C implementation:** [stringbuf.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1005)

Source: [stringbuf.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1004) · [isocline.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-488) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-489) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:489 (isocline: ic_char_is_filename_letter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-489) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_383867abf4cdf41d"></a>
## `ic_char_is_hexdigit`

Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_hexdigit ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_hexdigit`](../ui.lm2#L11457):**

```lm2
ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
```

**C implementation:** [stringbuf.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-984)

Source: [stringbuf.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-983) · [isocline.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-482) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-483) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:483 (isocline: ic_char_is_hexdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-483) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_10c607ac1a8c31d5"></a>
## `ic_char_is_idletter`

Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_idletter ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_idletter`](../ui.lm2#L11464):**

```lm2
ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
```

**C implementation:** [stringbuf.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-998)

Source: [stringbuf.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-997) · [isocline.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-485) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-486) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:486 (isocline: ic_char_is_idletter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-486) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_b92b4ce8654985ba"></a>
## `ic_char_is_letter`

Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_letter ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_letter`](../ui.lm2#L11471):**

```lm2
ui\terminal\isocline\ic_char_is_letter(input_s input_len)
```

**C implementation:** [stringbuf.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-991)

Source: [stringbuf.c:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-990) · [isocline.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-476) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-477) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:477 (isocline: ic_char_is_letter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-477) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_e821a131fb52d595"></a>
## `ic_char_is_nonseparator`

Convenience: character class for non-separators.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_nonseparator ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_nonseparator`](../ui.lm2#L11478):**

```lm2
ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
```

**C implementation:** [stringbuf.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-971)

Source: [stringbuf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-970) · [isocline.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-473) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-474) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:474 (isocline: ic_char_is_nonseparator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-474) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_179df7be17a1b099"></a>
## `ic_char_is_nonwhite`

Convenience: character class for non-whitespace `[^ \t\r\n]`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_nonwhite ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_nonwhite`](../ui.lm2#L11485):**

```lm2
ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
```

**C implementation:** [stringbuf.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-959)

Source: [stringbuf.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-958) · [isocline.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-465) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-466) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:466 (isocline: ic_char_is_nonwhite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-466) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_d86adefe37be8572"></a>
## `ic_char_is_separator`

Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_separator ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_separator`](../ui.lm2#L11493):**

```lm2
ui\terminal\isocline\ic_char_is_separator(input_s input_len)
```

<details>
<summary>Details from the library documentation</summary>

Convenience: character class for separators `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

</details>

**C implementation:** [stringbuf.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-964)

Source: [stringbuf.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-963) · [isocline.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-468) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-471) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:471 (isocline: ic_char_is_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-471) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_d8ef1e0e6a226db6"></a>
## `ic_char_is_white`

Convenience: character class for whitespace `[ \t\r\n]`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_white ( const char * s , long len )
```

**Native result:** `bool`.

**Call shape [`ic_char_is_white`](../ui.lm2#L11500):**

```lm2
ui\terminal\isocline\ic_char_is_white(input_s input_len)
```

<a id="worked-capi_d8ef1e0e6a226db6"></a>
**LMX example · `ic_char_is_white`**

Record the answer from `ic_char_is_white` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_char_is_white(s len)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [stringbuf.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-952)

Source: [stringbuf.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-951) · [isocline.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-462) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435) · [isocline.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-463) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:463 (isocline: ic_char_is_white)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-463) · [LMX adapter: ui.lm2:11435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11435)


<a id="method-capi_5905a580de9b7c96"></a>
## `ic_complete_filename`

Complete a filename.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const: @char` | Input prefix for which matching completion candidates are requested. † |
| `dir_separator` | `char` | Separator appended after a completed directory name, or zero to append none. † |
| `roots` | `const: @char` | Semicolon-separated root-directory list, or null for the current directory. † |
| `extensions` | `const: @char` | Semicolon-separated allowed-extension list, or null to accept every extension. † |

```c
void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )
```

**Native result:** `void`.

**Call shape [`ic_complete_filename`](../ui.lm2#L11688):**

```lm2
ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
```

<details>
<summary>Details from the library documentation</summary>

Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

</details>

**C implementation:** [completers.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-673)

Source: [isocline.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-199) · [LMX adapter: ui.lm2:11672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11672) · [isocline.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-213) · [LMX adapter: ui.lm2:11672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11672)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:213 (isocline: ic_complete_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-213) · [LMX adapter: ui.lm2:11672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11672)


<a id="method-capi_5c5092158630d737"></a>
## `ic_complete_qword`

Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const: @char` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `@ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |

```c
void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

**Native result:** `void`.

**Call shape [`ic_complete_qword`](../ui.lm2#L11791):**

```lm2
ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
```

<details>
<summary>Details from the library documentation</summary>

Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function.

The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

see: ic_complete_quoted_word() to customize the word boundary, quotes etc.

</details>

**C implementation:** [completers.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-126)

Source: [isocline.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-234) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776) · [isocline.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-251) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:251 (isocline: ic_complete_qword)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-251) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776)


<a id="method-capi_348e806bef8cd59e"></a>
## `ic_complete_qword_ex`

Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const: @char` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |
| `escape_char` | `char` | Character used to escape special characters in a quoted completion word. † |
| `quote_chars` | `const: @char` | Set of quotation characters recognized around a completion word. † |

```c
void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )
```

**Native result:** `void`.

**Call shape [`ic_complete_qword_ex`](../ui.lm2#L11771):**

```lm2
ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
```

<details>
<summary>Details from the library documentation</summary>

see: ic_complete_word() which uses the default values for `non_word_chars`, `quote_chars` and `\` for escape characters.

</details>

Source: [isocline.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-255) · [LMX adapter: ui.lm2:11751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11751) · [isocline.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-262) · [LMX adapter: ui.lm2:11751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11751)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:262 (isocline: ic_complete_qword_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-262) · [LMX adapter: ui.lm2:11751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11751)


<a id="method-capi_1d78493910db1d65"></a>
## `ic_complete_word`

Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const: @char` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `@ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |

```c
void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

**Native result:** `void`.

**Call shape [`ic_complete_word`](../ui.lm2#L11805):**

```lm2
ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
```

<details>
<summary>Details from the library documentation</summary>

see: ic_complete_qword() for completing quoted and escaped tokens.

</details>

**C implementation:** [completers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-40)

Source: [isocline.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-222) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776) · [isocline.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-231) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:231 (isocline: ic_complete_word)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-231) · [LMX adapter: ui.lm2:11776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11776)


<a id="method-capi_629408f068cd8c4f"></a>
## `ic_completion_arg`

Get the completion argument passed to `ic_set_completer`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `@`.

```c
void * ic_completion_arg ( const ic_completion_env_t * cenv )
```

**Native result:** `void *`.

**Call shape [`ic_completion_arg`](../ui.lm2#L12081):**

```lm2
ui\terminal\isocline\ic_completion_arg(input_cenv)
```

**C implementation:** [completions.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-157)

Source: [isocline.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-417) · [LMX adapter: ui.lm2:12074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12074) · [isocline.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-418) · [LMX adapter: ui.lm2:12074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12074)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:418 (isocline: ic_completion_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-418) · [LMX adapter: ui.lm2:12074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12074)


<a id="method-capi_2ba5b3b835203e44"></a>
## `ic_completion_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `cursor` | `@long` | Receives the current cursor position within the completion input. † |

**LMX result type:** `const: @char`.

```c
const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )
```

**Native result:** `const char *`.

**Call form `ic_completion_input`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-415) · [LMX description: text_hash_extra_isocline.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:415 (isocline: ic_completion_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-415) · [LMX description: text_hash_extra_isocline.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-65)


<a id="method-capi_8b28f10be45f8b3b"></a>
## `ic_enable_auto_tab`

Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic completion after an unambiguous result and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_auto_tab ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_auto_tab`](../ui.lm2#L11860):**

```lm2
ui\terminal\isocline\ic_enable_auto_tab(input_enable)
```

**C implementation:** [isocline.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-225)

Source: [isocline.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-350) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-353) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:353 (isocline: ic_enable_auto_tab)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-353) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_80c8c2b51174a179"></a>
## `ic_enable_beep`

Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables the audible terminal bell and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_beep ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_beep`](../ui.lm2#L11867):**

```lm2
ui\terminal\isocline\ic_enable_beep(input_enable)
```

**C implementation:** [isocline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-190)

Source: [isocline.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-337) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-340) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:340 (isocline: ic_enable_beep)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-340) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_e8b4777b3c3a90ca"></a>
## `ic_enable_brace_insertion`

Enable automatic brace insertion (enabled by default).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic insertion of matching closing braces and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_brace_insertion ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_brace_insertion`](../ui.lm2#L11873):**

```lm2
ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
```

**C implementation:** [isocline.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-300)

Source: [isocline.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-395) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-396) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:396 (isocline: ic_enable_brace_insertion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-396) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_15dd6f79bd8d6688"></a>
## `ic_enable_brace_matching`

Enable highlighting of matching braces (and error highlight unmatched braces).`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables visual highlighting of matching braces and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_brace_matching ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_brace_matching`](../ui.lm2#L11879):**

```lm2
ui\terminal\isocline\ic_enable_brace_matching(input_enable)
```

**C implementation:** [isocline.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-281)

Source: [isocline.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-388) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-389) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:389 (isocline: ic_enable_brace_matching)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-389) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_24d07236d0cdd56d"></a>
## `ic_enable_color`

Disable or enable color output (enabled by default). Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables coloured terminal output and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_color ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_color`](../ui.lm2#L11885):**

```lm2
ui\terminal\isocline\ic_enable_color(input_enable)
```

<a id="worked-capi_24d07236d0cdd56d"></a>
**LMX example · `ic_enable_color`**

Record the answer from `ic_enable_color` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_color(enable)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [isocline.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-195)

Source: [isocline.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-342) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-344) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:344 (isocline: ic_enable_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-344) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_622cbac067f022e1"></a>
## `ic_enable_completion_preview`

Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables preview of the selected completion in the edited line and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_completion_preview ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_completion_preview`](../ui.lm2#L11891):**

```lm2
ui\terminal\isocline\ic_enable_completion_preview(input_enable)
```

**C implementation:** [isocline.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-232)

Source: [isocline.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-355) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-357) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:357 (isocline: ic_enable_completion_preview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-357) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_2a95c471382a3a05"></a>
## `ic_enable_highlight`

Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables syntax highlighting of the edited input and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_highlight ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_highlight`](../ui.lm2#L11898):**

```lm2
ui\terminal\isocline\ic_enable_highlight(input_enable)
```

**C implementation:** [isocline.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-267)

Source: [isocline.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-377) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-380) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:380 (isocline: ic_enable_highlight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-380) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_2322d43fc14d4e73"></a>
## `ic_enable_hint`

Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables inline completion hints and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_hint ( bool enable )
```

**Result:** the previous setting.

**Call shape [`ic_enable_hint`](../ui.lm2#L11905):**

```lm2
ui\terminal\isocline\ic_enable_hint(input_enable)
```

<a id="worked-capi_2322d43fc14d4e73"></a>
**LMX example · `ic_enable_hint`**

Record the answer from `ic_enable_hint` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_hint(enable)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [isocline.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-246)

Source: [isocline.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-369) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-372) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:372 (isocline: ic_enable_hint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-372) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_a2e86ada4ec39d1c"></a>
## `ic_enable_history_duplicates`

Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables duplicate entries in the command history and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_history_duplicates ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_history_duplicates`](../ui.lm2#L11911):**

```lm2
ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
```

<a id="worked-capi_a2e86ada4ec39d1c"></a>
**LMX example · `ic_enable_history_duplicates`**

Record the answer from `ic_enable_history_duplicates` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_history_duplicates(enable)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [isocline.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-200)

Source: [isocline.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-346) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-348) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:348 (isocline: ic_enable_history_duplicates)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-348) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_dfc58e9acc2bffe6"></a>
## `ic_enable_inline_help`

Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables inline help for completion candidates and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_inline_help ( bool enable )
```

**Result:** the previous setting.

**Call shape [`ic_enable_inline_help`](../ui.lm2#L11919):**

```lm2
ui\terminal\isocline\ic_enable_inline_help(input_enable)
```

**C implementation:** [isocline.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-274)

Source: [isocline.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-364) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-367) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:367 (isocline: ic_enable_inline_help)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-367) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_422d348f9b1d291d"></a>
## `ic_enable_multiline`

Disable or enable multi-line input (enabled by default). Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables multiline input editing and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_multiline ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_multiline`](../ui.lm2#L11925):**

```lm2
ui\terminal\isocline\ic_enable_multiline(input_enable)
```

**C implementation:** [isocline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-183)

Source: [isocline.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-333) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-335) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:335 (isocline: ic_enable_multiline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-335) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_98333dcc06c73619"></a>
## `ic_enable_multiline_indent`

Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic indentation of continuation lines and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_multiline_indent ( bool enable )
```

**Native result:** `bool`.

**Call shape [`ic_enable_multiline_indent`](../ui.lm2#L11932):**

```lm2
ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
```

**C implementation:** [isocline.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-239)

Source: [isocline.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-359) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853) · [isocline.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-362) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:362 (isocline: ic_enable_multiline_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-362) · [LMX adapter: ui.lm2:11853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11853)


<a id="method-capi_687bed36b02f2175"></a>
## `ic_free`

Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory returned by isocline allocation or line-reading functions to release. † |

```c
void ic_free ( void * p )
```

**Native result:** `void`.

**Call shape [`ic_free`](../ui.lm2#L12051):**

```lm2
ui\terminal\isocline\ic_free(input_p)
```

<a id="worked-capi_687bed36b02f2175"></a>
**LMX example · `ic_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    ui\terminal\isocline\ic_free(p)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ic_free`.

**C implementation:** [isocline.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-334)

Source: [isocline.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-612) · [LMX adapter: ui.lm2:12046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12046) · [isocline.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-613) · [LMX adapter: ui.lm2:12046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12046)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:613 (isocline: ic_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-613) · [LMX adapter: ui.lm2:12046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12046)


<a id="method-capi_5f0f01bf97f0d71a"></a>
## `ic_get_continuation_prompt_marker`

Get the current continuation prompt marker.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * ic_get_continuation_prompt_marker ( void )
```

**Native result:** `const char *`.

**Call shape [`ic_get_continuation_prompt_marker`](../ui.lm2#L11969):**

```lm2
ui\terminal\isocline\ic_get_continuation_prompt_marker()
```

**C implementation:** [isocline.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-173)

Source: [isocline.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-330) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963) · [isocline.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-331) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:331 (isocline: ic_get_continuation_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-331) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963)


<a id="method-capi_2b0d81eabe873216"></a>
## `ic_get_prompt_marker`

Get the current prompt marker.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * ic_get_prompt_marker ( void )
```

**Native result:** `const char *`.

**Call shape [`ic_get_prompt_marker`](../ui.lm2#L11975):**

```lm2
ui\terminal\isocline\ic_get_prompt_marker()
```

**C implementation:** [isocline.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-168)

Source: [isocline.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-327) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963) · [isocline.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-328) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:328 (isocline: ic_get_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-328) · [LMX adapter: ui.lm2:11963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11963)


<a id="method-capi_997c2493e3e5d4c7"></a>
## `ic_has_completions`

Do we have already some completions?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `native_bool`.

```c
bool ic_has_completions ( const ic_completion_env_t * cenv )
```

**Native result:** `bool`.

**Call shape [`ic_has_completions`](../ui.lm2#L12063):**

```lm2
ui\terminal\isocline\ic_has_completions(input_cenv)
```

<a id="worked-capi_997c2493e3e5d4c7"></a>
**LMX example · `ic_has_completions`**

Record the answer from `ic_has_completions` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_has_completions(cenv)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [completions.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-161)

Source: [isocline.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-420) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056) · [isocline.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-421) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:421 (isocline: ic_has_completions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-421) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056)


<a id="method-capi_9741ce80f92e34e8"></a>
## `ic_highlight`

Set the style of characters starting at position `pos`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Highlighting environment associating style spans with the current edited input. † |
| `pos` | `long` | Starting input position of the text span to style. † |
| `count` | `long` | Number of input positions covered by the style span. † |
| `style` | `const: @char` | Named style or style specification applied to the selected text. † |

```c
void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )
```

**Native result:** `void`.

**Call shape [`ic_highlight`](../ui.lm2#L11836):**

```lm2
ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
```

**C implementation:** [highlight.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-106)

Source: [isocline.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-283) · [LMX adapter: ui.lm2:11826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11826) · [isocline.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-284) · [LMX adapter: ui.lm2:11826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:284 (isocline: ic_highlight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-284) · [LMX adapter: ui.lm2:11826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11826)


<a id="method-capi_d7f50b7bf1ecd77c"></a>
## `ic_highlight_formatted`

Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Highlighting environment associating style spans with the current edited input. † |
| `input` | `const: @char` | Original edited text whose characters must match the formatted version after tags are removed. † |
| `formatted` | `const: @char` | The same input text annotated with bbcode style tags. † |

```c
void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )
```

**Native result:** `void`.

**Call shape [`ic_highlight_formatted`](../ui.lm2#L11821):**

```lm2
ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
```

**C implementation:** [highlight.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-111)

Source: [isocline.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-290) · [LMX adapter: ui.lm2:11810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11810) · [isocline.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-294) · [LMX adapter: ui.lm2:11810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11810)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:294 (isocline: ic_highlight_formatted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-294) · [LMX adapter: ui.lm2:11810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11810)


<a id="method-capi_500d39e44a73e125"></a>
## `ic_history_add`

Add an entry to the history

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `entry` | `const: @char` | Input line added to the editable command history. † |

```c
void ic_history_add ( const char * entry )
```

**Native result:** `void`.

**Call shape [`ic_history_add`](../ui.lm2#L11193):**

```lm2
ui\terminal\isocline\ic_history_add(input_entry)
```

**C implementation:** [isocline.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-215)

Source: [isocline.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-140) · [LMX adapter: ui.lm2:11188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11188) · [isocline.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-141) · [LMX adapter: ui.lm2:11188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:141 (isocline: ic_history_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-141) · [LMX adapter: ui.lm2:11188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11188)


<a id="method-capi_abff5f08250e384c"></a>
## `ic_history_clear`

Clear the history.

### Arguments

No arguments.

```c
void ic_history_clear ( void )
```

**Native result:** `void`.

**Call shape [`ic_history_clear`](../ui.lm2#L12003):**

```lm2
ui\terminal\isocline\ic_history_clear()
```

**C implementation:** [isocline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-220)

Source: [isocline.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-137) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-138) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:138 (isocline: ic_history_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-138) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_7421b425a9a54bdf"></a>
## `ic_history_remove_last`

Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

### Arguments

No arguments.

```c
void ic_history_remove_last ( void )
```

**Native result:** `void`.

**Call shape [`ic_history_remove_last`](../ui.lm2#L12010):**

```lm2
ui\terminal\isocline\ic_history_remove_last()
```

**C implementation:** [isocline.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-210)

Source: [isocline.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-133) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-135) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:135 (isocline: ic_history_remove_last)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-135) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_657f2b3320c8eced"></a>
## `ic_init_custom_alloc`

Initialize with custom allocation functions. This must be called as the first function in a program!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_malloc` | `@ic_malloc_fun_t` | Custom callback allocating a block of the requested byte size. † |
| `_realloc` | `@ic_realloc_fun_t` | Custom callback resizing a previously allocated block. † |
| `_free` | `@ic_free_fun_t` | Custom callback releasing a previously allocated block. † |

```c
void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )
```

**Native result:** `void`.

**Call form `ic_init_custom_alloc`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-608) · [LMX description: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90) · [isocline.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-610) · [LMX description: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:610 (isocline: ic_init_custom_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-610) · [LMX description: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-90)


<a id="method-capi_bfb5c7eccd0dffdb"></a>
## `ic_is_token`

Convenience: If this is a token start, return the length. Otherwise return 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |

**LMX result type:** `long`.

```c
long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )
```

**Native result:** `long`.

**Call shape [`ic_is_token`](../ui.lm2#L11536):**

```lm2
ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
```

<details>
<summary>Details from the library documentation</summary>

Convenience: If this is a token start, returns the length (or <= 0 if not found).

</details>

**C implementation:** [stringbuf.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1012)

Source: [stringbuf.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1011) · [isocline.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-492) · [LMX adapter: ui.lm2:11526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11526) · [isocline.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-493) · [LMX adapter: ui.lm2:11526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11526)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:493 (isocline: ic_is_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-493) · [LMX adapter: ui.lm2:11526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11526)


<a id="method-capi_641e05dcd89c8be1"></a>
## `ic_istarts_with`

Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text whose initial characters are compared with a prefix. † |
| `prefix` | `const: @char` | Prefix text tested against the beginning of the input. † |

**LMX result type:** `native_bool`.

```c
bool ic_istarts_with ( const char * s , const char * prefix )
```

**Native result:** `bool`.

**Call shape [`ic_istarts_with`](../ui.lm2#L11248):**

```lm2
ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
```

**C implementation:** [common.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-103)

Source: [isocline.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-458) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241) · [isocline.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-459) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:459 (isocline: ic_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-459) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241)


<a id="method-capi_5e2f6139bac65a1b"></a>
## `ic_malloc`

Allocate using the current memory allocator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sz` | `size_t` | Number of bytes requested from the configured allocator. † |

**LMX result type:** `@`.

```c
void * ic_malloc ( size_t sz )
```

**Native result:** `void *`.

**Call shape [`ic_malloc`](../ui.lm2#L12092):**

```lm2
ui\terminal\isocline\ic_malloc(input_sz)
```

<a id="worked-capi_5e2f6139bac65a1b"></a>
**LMX example · `ic_malloc`**

Save the address returned by `ic_malloc` and check it before accessing the data.

```lm2
@: address := ui\terminal\isocline\ic_malloc(sz)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [isocline.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-339)

Source: [isocline.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-615) · [LMX adapter: ui.lm2:12086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12086) · [isocline.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-616) · [LMX adapter: ui.lm2:12086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12086)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:616 (isocline: ic_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-616) · [LMX adapter: ui.lm2:12086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12086)


<a id="method-capi_6ec3857fc0d04bd9"></a>
## `ic_match_any_token`

Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |
| `tokens` | `const: @@char` | Zero-terminated array of candidate token strings. † |

**LMX result type:** `long`.

```c
long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )
```

**Native result:** `long`.

**Call shape [`ic_match_any_token`](../ui.lm2#L11574):**

```lm2
ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
```

<details>
<summary>Details from the library documentation</summary>

Convenience: Do any of the specified tokens match?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
Ensures not to match prefixes or suffixes.
E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0.

</details>

**C implementation:** [stringbuf.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1045)

Source: [stringbuf.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1041) · [isocline.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-502) · [LMX adapter: ui.lm2:11560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11560) · [isocline.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-506) · [LMX adapter: ui.lm2:11560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11560)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:506 (isocline: ic_match_any_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-506) · [LMX adapter: ui.lm2:11560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11560)


<a id="method-capi_d6fdec3a5dc59fb4"></a>
## `ic_match_token`

Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |
| `token` | `const: @char` | Token text to match at the selected position. † |

**LMX result type:** `long`.

```c
long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )
```

**Native result:** `long`.

**Call shape [`ic_match_token`](../ui.lm2#L11555):**

```lm2
ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
```

<details>
<summary>Details from the library documentation</summary>

Convenience: Does this match the specified token?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0.

</details>

**C implementation:** [stringbuf.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1030)

Source: [stringbuf.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1027) · [isocline.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-495) · [LMX adapter: ui.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11541) · [isocline.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-499) · [LMX adapter: ui.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11541)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:499 (isocline: ic_match_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-499) · [LMX adapter: ui.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11541)


<a id="method-capi_9281e5076b28b044"></a>
## `ic_next_char`

Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 text in which the adjacent code-point boundary is located. † |
| `pos` | `long` | Current byte offset from which the adjacent UTF-8 boundary is sought. † |

**LMX result type:** `long`.

```c
long ic_next_char ( const char * s , long pos )
```

**Native result:** `long`.

**Call shape [`ic_next_char`](../ui.lm2#L11513):**

```lm2
ui\terminal\isocline\ic_next_char(input_s input_pos)
```

**C implementation:** [stringbuf.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-926)

Source: [isocline.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-451) · [LMX adapter: ui.lm2:11504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11504) · [isocline.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-453) · [LMX adapter: ui.lm2:11504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11504)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:453 (isocline: ic_next_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-453) · [LMX adapter: ui.lm2:11504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11504)

<a id="scenario-more_systems_isocline_utf8_positions"></a>
**Move through UTF-8 characters**

The code points in “Aé猫” occupy one, two and three bytes. Ask isocline for the next and previous character boundaries.

```lm3
include: "../bindings/ui.lm2"
include: "../bindings/standard.lm2"

MoreSystemsIsoclineUtf8Positions:
    return: int
    run:
        []char: text := "Aé猫"
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 0) = 1)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 1) = 3)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 3) = 6)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 6) = -1)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 6) = 3)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 3) = 1)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 1) = 0)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 0) = -1)
        Standard\puts("UTF-8 boundaries = 0, 1, 3, 6")
        return: 0
```

Forward offsets are 1, 3 and 6; backward offsets are 3, 1 and 0. Moving beyond either end returns −1.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7bf81d9788fd6f6e"></a>
## `ic_prev_char`

------------------------------------------------------------- String helpers -------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | UTF-8 text in which the adjacent code-point boundary is located. † |
| `pos` | `long` | Current byte offset from which the adjacent UTF-8 boundary is sought. † |

**LMX result type:** `long`.

```c
long ic_prev_char ( const char * s , long pos )
```

**Native result:** `long`.

**Call shape [`ic_prev_char`](../ui.lm2#L11521):**

```lm2
ui\terminal\isocline\ic_prev_char(input_s input_pos)
```

<a id="worked-capi_7bf81d9788fd6f6e"></a>
**LMX example · `ic_prev_char`**

Compare the result of `ic_prev_char` with a reference value `expected` of the same type.

```lm2
long: observed := ui\terminal\isocline\ic_prev_char(s pos)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [stringbuf.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-918)

Source: [stringbuf.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-914) · [isocline.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-449) · [LMX adapter: ui.lm2:11504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11504)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:449 (isocline: ic_prev_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-449) · [LMX adapter: ui.lm2:11504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11504)


<a id="method-capi_9da3a00da448844b"></a>
## `ic_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text to write to the terminal. † |

```c
void ic_print ( const char * s )
```

**Native result:** `void`.

**Call shape [`ic_print`](../ui.lm2#L11263):**

```lm2
ui\terminal\isocline\ic_print(input_s)
```

**C implementation:** [isocline.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-123)

Source: [isocline.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-92) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:92 (isocline: ic_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-92) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)


<a id="method-capi_2e76b63a2d3af3e1"></a>
## `ic_printf`

Print formatted with bbcode markup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void ic_printf ( const char * fmt , ... )
```

**Native result:** `void`.

**Call form `ic_printf`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

see: ic_print()

</details>

**C implementation:** [isocline.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-111)

Source: [isocline.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-98) · [LMX description: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101) · [isocline.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-100) · [LMX description: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:100 (isocline: ic_printf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-100) · [LMX description: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-101)


<a id="method-capi_8622c71372dcb45a"></a>
## `ic_println`

Print with bbcode markup ending with a newline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text to write to the terminal. † |

```c
void ic_println ( const char * s )
```

**Native result:** `void`.

**Call shape [`ic_println`](../ui.lm2#L11269):**

```lm2
ui\terminal\isocline\ic_println(input_s)
```

<a id="worked-capi_8622c71372dcb45a"></a>
**LMX example · `ic_println`**

Count calls to `ic_println` while processing the next item.

```lm2
if: hasItem
    ui\terminal\isocline\ic_println(s)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

see: ic_print()

</details>

**C implementation:** [isocline.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-128)

Source: [isocline.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-94) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259) · [isocline.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-96) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:96 (isocline: ic_println)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-96) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)


<a id="method-capi_209ce23533dedb8d"></a>
## `ic_readline`

Read input from the user using rich editing abilities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_text` | `const: @char` | The prompt text, can be NULL for the default (""). The displayed prompt becomes `prompt_text` followed by the `prompt_marker` ("> "). |

**LMX result type:** `@char`.

```c
char * ic_readline ( const char * prompt_text )
```

**Result:** the heap allocated input on succes, which should be `free`d by the caller.
Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

If the standard input (`stdin`) has no editing capability
(like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
the input is read directly from the input stream up to the
next line without editing capability.
See also `ic_set_prompt_marker`(), `ic_style_def`()

**Call shape [`ic_readline`](../ui.lm2#L11227):**

```lm2
ui\terminal\isocline\ic_readline(input_prompt_text)
```

<a id="worked-capi_209ce23533dedb8d"></a>
**LMX example · `ic_readline`**

Save the address returned by `ic_readline` and check it before accessing the data.

```lm2
@char: address := ui\terminal\isocline\ic_readline(prompt_text)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

see: ic_set_prompt_marker(), ic_style_def()

</details>

**C implementation:** [isocline.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-58)

Source: [isocline.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-51) · [LMX adapter: ui.lm2:11215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11215) · [isocline.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-64) · [LMX adapter: ui.lm2:11215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11215)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:64 (isocline: ic_readline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-64) · [LMX adapter: ui.lm2:11215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11215)


<a id="method-capi_3452f8f3be11817e"></a>
## `ic_readline_ex`

------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_text` | `const: @char` | Prompt text displayed before the editable input line. † |
| `completer` | `@ic_completer_fun_t` | Callback producing completion suggestions for this input line. † |
| `completer_arg` | `@` | Application context passed to the line's completion callback. † |
| `highlighter` | `@ic_highlight_fun_t` | Callback assigning syntax styles to the edited input. † |
| `highlighter_arg` | `@` | Application context passed to the line's highlighting callback. † |

**LMX result type:** `@char`.

```c
char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )
```

**Native result:** `char *`.

**Call shape [`ic_readline_ex`](../ui.lm2#L11594):**

```lm2
ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
```

**C implementation:** [isocline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-459)

Source: [isocline.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-455) · [isocline.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-309) · [LMX adapter: ui.lm2:11579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11579)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:309 (isocline: ic_readline_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-309) · [LMX adapter: ui.lm2:11579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11579)


<a id="method-capi_3393fa33dc42a126"></a>
## `ic_set_default_completer`

Set the default completion handler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `completer` | `@ic_completer_fun_t` | The completion function |
| `arg` | `@` | Argument passed to the `completer.` There can only be one default completion function, setting it again disables the previous one. The initial completer use `ic_complete_filename`. |

```c
void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )
```

**Native result:** `void`.

**Call shape [`ic_set_default_completer`](../ui.lm2#L11652):**

```lm2
ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
```

**C implementation:** [completions.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-291)

Source: [isocline.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-167) · [LMX adapter: ui.lm2:11644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11644) · [isocline.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-172) · [LMX adapter: ui.lm2:11644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11644)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:172 (isocline: ic_set_default_completer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-172) · [LMX adapter: ui.lm2:11644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11644)


<a id="method-capi_8d62eb5031ab95ec"></a>
## `ic_set_default_highlighter`

Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `highlighter` | `@ic_highlight_fun_t` | Callback assigning syntax styles to the edited input. † |
| `arg` | `@` | Application context passed to the default highlighting callback. † |

```c
void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )
```

**Native result:** `void`.

**Call shape [`ic_set_default_highlighter`](../ui.lm2#L11848):**

```lm2
ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
```

**C implementation:** [isocline.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-327)

Source: [isocline.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-279) · [LMX adapter: ui.lm2:11841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11841) · [isocline.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-281) · [LMX adapter: ui.lm2:11841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11841)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:281 (isocline: ic_set_default_highlighter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-281) · [LMX adapter: ui.lm2:11841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11841)


<a id="method-capi_92c9323cfd89adde"></a>
## `ic_set_hint_delay`

Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delay_ms` | `long` | Delay in milliseconds before a completion hint is shown. † |

**LMX result type:** `long`.

```c
long ic_set_hint_delay ( long delay_ms )
```

**Native result:** `long`.

**Call shape [`ic_set_hint_delay`](../ui.lm2#L11408):**

```lm2
ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
```

**C implementation:** [isocline.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-253)

Source: [isocline.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-374) · [LMX adapter: ui.lm2:11402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11402) · [isocline.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-375) · [LMX adapter: ui.lm2:11402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11402)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:375 (isocline: ic_set_hint_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-375) · [LMX adapter: ui.lm2:11402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11402)


<a id="method-capi_614d49baf463b821"></a>
## `ic_set_history`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const: @char` | File path used to persist command history, or null for history kept only in memory. † |
| `max_entries` | `long` | Maximum number of command-history entries retained. † |

```c
void ic_set_history ( const char * fname , long max_entries )
```

**Native result:** `void`.

**Call shape [`ic_set_history`](../ui.lm2#L11431):**

```lm2
ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
```

**C implementation:** [isocline.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-205)

Source: [isocline.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-131) · [LMX adapter: ui.lm2:11425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11425)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:131 (isocline: ic_set_history)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-131) · [LMX adapter: ui.lm2:11425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11425)


<a id="method-capi_a50a297a2d4013fe"></a>
## `ic_set_insertion_braces`

Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `brace_pairs` | `const: @char` | Paired opening and closing characters used for automatic insertion or matching. † |

```c
void ic_set_insertion_braces ( const char * brace_pairs )
```

**Native result:** `void`.

**Call shape [`ic_set_insertion_braces`](../ui.lm2#L11178):**

```lm2
ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
```

**C implementation:** [isocline.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-307)

Source: [isocline.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-398) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173) · [isocline.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-400) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:400 (isocline: ic_set_insertion_braces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-400) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173)


<a id="method-capi_80a212c5dc28c113"></a>
## `ic_set_matching_braces`

Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `brace_pairs` | `const: @char` | Paired opening and closing characters used for automatic insertion or matching. † |

```c
void ic_set_matching_braces ( const char * brace_pairs )
```

**Native result:** `void`.

**Call shape [`ic_set_matching_braces`](../ui.lm2#L11184):**

```lm2
ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
```

**C implementation:** [isocline.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-288)

Source: [isocline.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-391) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173) · [isocline.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-393) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:393 (isocline: ic_set_matching_braces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-393) · [LMX adapter: ui.lm2:11173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11173)


<a id="method-capi_d8d999215646486a"></a>
## `ic_set_prompt_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_marker` | `const: @char` | Marker shown with the first line's input prompt. † |
| `continuation_prompt_marker` | `const: @char` | Marker shown for continuation lines in multiline input. † |

```c
void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )
```

**Native result:** `void`.

**Call shape [`ic_set_prompt_marker`](../ui.lm2#L11211):**

```lm2
ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
```

**C implementation:** [isocline.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-178)

Source: [isocline.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-325) · [LMX adapter: ui.lm2:11206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11206)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:325 (isocline: ic_set_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-325) · [LMX adapter: ui.lm2:11206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11206)


<a id="method-capi_6c5fcf7acf42bfcd"></a>
## `ic_set_tty_esc_delay`

Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `initial_delay_ms` | `long` | Millisecond timeout after an initial escape byte while waiting for a terminal key sequence. † |
| `followup_delay_ms` | `long` | Millisecond timeout for subsequent bytes of a terminal escape sequence. † |

```c
void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )
```

**Native result:** `void`.

**Call shape [`ic_set_tty_esc_delay`](../ui.lm2#L11420):**

```lm2
ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
```

**C implementation:** [isocline.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-260)

Source: [isocline.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-383) · [LMX adapter: ui.lm2:11412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11412) · [isocline.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-386) · [LMX adapter: ui.lm2:11412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11412)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:386 (isocline: ic_set_tty_esc_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-386) · [LMX adapter: ui.lm2:11412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11412)


<a id="method-capi_687d1351069a49c0"></a>
## `ic_starts_with`

Convenience: does a string `s` starts with a given `prefix` ?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text whose initial characters are compared with a prefix. † |
| `prefix` | `const: @char` | Prefix text tested against the beginning of the input. † |

**LMX result type:** `native_bool`.

```c
bool ic_starts_with ( const char * s , const char * prefix )
```

**Native result:** `bool`.

**Call shape [`ic_starts_with`](../ui.lm2#L11255):**

```lm2
ui\terminal\isocline\ic_starts_with(input_s input_prefix)
```

<details>
<summary>Details from the library documentation</summary>

-------------------------------------------------------------
String matching
-------------------------------------------------------------

</details>

**C implementation:** [common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-80)

Source: [common.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-76) · [isocline.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-455) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241) · [isocline.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-456) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:456 (isocline: ic_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-456) · [LMX adapter: ui.lm2:11241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11241)


<a id="method-capi_5c9430ea973b3a65"></a>
## `ic_stop_completing`

Do we already have enough completions and should we return if possible? (for improved latency)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `native_bool`.

```c
bool ic_stop_completing ( const ic_completion_env_t * cenv )
```

**Native result:** `bool`.

**Call shape [`ic_stop_completing`](../ui.lm2#L12070):**

```lm2
ui\terminal\isocline\ic_stop_completing(input_cenv)
```

<a id="worked-capi_5c9430ea973b3a65"></a>
**LMX example · `ic_stop_completing`**

Record the answer from `ic_stop_completing` and count true results.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_stop_completing(cenv)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [completions.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-165)

Source: [isocline.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-423) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056) · [isocline.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-424) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:424 (isocline: ic_stop_completing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-424) · [LMX adapter: ui.lm2:12056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12056)


<a id="method-capi_cbe84f70431e3246"></a>
## `ic_strdup`

Duplicate a string using the current memory allocator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated string copied with the configured isocline allocator. † |

**LMX result type:** `const: @char`.

```c
const char * ic_strdup ( const char * s )
```

**Native result:** `const char *`.

**Call shape [`ic_strdup`](../ui.lm2#L11237):**

```lm2
ui\terminal\isocline\ic_strdup(input_s)
```

**C implementation:** [isocline.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-344)

Source: [isocline.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-618) · [LMX adapter: ui.lm2:11231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11231) · [isocline.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-619) · [LMX adapter: ui.lm2:11231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11231)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:619 (isocline: ic_strdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-619) · [LMX adapter: ui.lm2:11231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11231)


<a id="method-capi_38e0ba10921e93bd"></a>
## `ic_style_close`

End a global style.

### Arguments

No arguments.

```c
void ic_style_close ( void )
```

**Native result:** `void`.

**Call shape [`ic_style_close`](../ui.lm2#L12016):**

```lm2
ui\terminal\isocline\ic_style_close()
```

<a id="worked-capi_38e0ba10921e93bd"></a>
**LMX example · `ic_style_close`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    ui\terminal\isocline\ic_style_close()
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ic_style_close`.

**C implementation:** [isocline.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-143)

Source: [isocline.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-116) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-117) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:117 (isocline: ic_style_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-117) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_5f3f2441b053e3a5"></a>
## `ic_style_def`

Define or redefine a style.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style_name` | `const: @char` | The name of the style. |
| `fmt` | `const: @char` | The `fmt` string is the content of a tag and can contain other styles. This is very useful to theme the output of a program by assigning standard styles like `em` or `warning` etc. |

```c
void ic_style_def ( const char * style_name , const char * fmt )
```

**Native result:** `void`.

**Call shape [`ic_style_def`](../ui.lm2#L11292):**

```lm2
ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
```

**C implementation:** [isocline.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-133)

Source: [isocline.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-106) · [LMX adapter: ui.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11285) · [isocline.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-111) · [LMX adapter: ui.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11285)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:111 (isocline: ic_style_def)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-111) · [LMX adapter: ui.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11285)


<a id="method-capi_b111cd99f579832a"></a>
## `ic_style_open`

Start a global style that is only reset when calling a matching ic_style_close().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Style specification opened for subsequent formatted text. † |

```c
void ic_style_open ( const char * fmt )
```

**Native result:** `void`.

**Call shape [`ic_style_open`](../ui.lm2#L11202):**

```lm2
ui\terminal\isocline\ic_style_open(input_fmt)
```

<a id="worked-capi_b111cd99f579832a"></a>
**LMX example · `ic_style_open`**

Count calls to `ic_style_open` while processing the next item.

```lm2
if: hasItem
    ui\terminal\isocline\ic_style_open(fmt)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [isocline.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-138)

Source: [isocline.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-113) · [LMX adapter: ui.lm2:11197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11197) · [isocline.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-114) · [LMX adapter: ui.lm2:11197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:114 (isocline: ic_style_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-114) · [LMX adapter: ui.lm2:11197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11197)


<a id="method-capi_28cc46224cff211a"></a>
## `ic_term_bold`

Set text attribute to bold.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables bold text and false disables it. † |

```c
void ic_term_bold ( bool enable )
```

**Native result:** `void`.

**Call shape [`ic_term_bold`](../ui.lm2#L11941):**

```lm2
ui\terminal\isocline\ic_term_bold(input_enable)
```

**C implementation:** [isocline.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-420)

Source: [isocline.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-548) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936) · [isocline.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-549) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:549 (isocline: ic_term_bold)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-549) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)


<a id="method-capi_3006fe08e240fc02"></a>
## `ic_term_color_ansi`

Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `foreground` | `native_bool` | True selects the foreground colour and false selects the background colour. † |
| `color` | `int` | ANSI terminal palette colour index. † |

```c
void ic_term_color_ansi ( bool foreground , int color )
```

**Native result:** `void`.

**Call shape [`ic_term_color_ansi`](../ui.lm2#L11626):**

```lm2
ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
```

**C implementation:** [isocline.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-440)

Source: [isocline.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-560) · [LMX adapter: ui.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11618) · [isocline.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-562) · [LMX adapter: ui.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11618)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:562 (isocline: ic_term_color_ansi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-562) · [LMX adapter: ui.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11618)


<a id="method-capi_e466eb5c034acf7b"></a>
## `ic_term_color_rgb`

Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `foreground` | `native_bool` | True selects the foreground colour and false selects the background colour. † |
| `color` | `uint32_t` | RGB colour packed into a 24-bit value. † |

```c
void ic_term_color_rgb ( bool foreground , uint32_t color )
```

**Native result:** `void`.

**Call shape [`ic_term_color_rgb`](../ui.lm2#L11639):**

```lm2
ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
```

**C implementation:** [isocline.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-447)

Source: [isocline.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-564) · [LMX adapter: ui.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11631) · [isocline.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-566) · [LMX adapter: ui.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11631)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:566 (isocline: ic_term_color_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-566) · [LMX adapter: ui.lm2:11631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11631)


<a id="method-capi_e446d263db9c2f4d"></a>
## `ic_term_done`

Call this when done with the terminal functions.

### Arguments

No arguments.

```c
void ic_term_done ( void )
```

**Native result:** `void`.

**Call shape [`ic_term_done`](../ui.lm2#L12022):**

```lm2
ui\terminal\isocline\ic_term_done()
```

**C implementation:** [isocline.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-365)

Source: [isocline.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-524) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-525) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:525 (isocline: ic_term_done)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-525) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_a173d8b3151bc214"></a>
## `ic_term_flush`

Flush the terminal output. (happens automatically on newline characters ('\n') as well).

### Arguments

No arguments.

```c
void ic_term_flush ( void )
```

**Native result:** `void`.

**Call shape [`ic_term_flush`](../ui.lm2#L12028):**

```lm2
ui\terminal\isocline\ic_term_flush()
```

**C implementation:** [isocline.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-371)

Source: [isocline.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-527) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-529) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:529 (isocline: ic_term_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-529) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_fbf6ed1ab4f53088"></a>
## `ic_term_get_color_bits`

Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int ic_term_get_color_bits ( void )
```

**Native result:** `int`.

**Call shape [`ic_term_get_color_bits`](../ui.lm2#L11985):**

```lm2
ui\terminal\isocline\ic_term_get_color_bits()
```

<details>
<summary>Details from the library documentation</summary>

- 1: monochrome (`monochrome`)
- 3: old ANSI terminal with 8 colors, using bold for bright (`8color`/`3bit`)
- 4: regular ANSI terminal with 16 colors.     (`16color`/`4bit`)
- 8: terminal with ANSI 256 color palette.     (`256color`/`8bit`)
- 24: true-color terminal with full RGB colors. (`truecolor`/`24bit`/`direct`)

</details>

**C implementation:** [isocline.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-414)

Source: [isocline.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-571) · [LMX adapter: ui.lm2:11978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11978) · [isocline.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-580) · [LMX adapter: ui.lm2:11978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11978)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:580 (isocline: ic_term_get_color_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-580) · [LMX adapter: ui.lm2:11978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11978)


<a id="method-capi_3957c08faa95c2f2"></a>
## `ic_term_init`

------------------------------------------------------------- Terminal -------------------------------------------------------------

### Arguments

No arguments.

```c
void ic_term_init ( void )
```

**Native result:** `void`.

**Call shape [`ic_term_init`](../ui.lm2#L12035):**

```lm2
ui\terminal\isocline\ic_term_init()
```

**C implementation:** [isocline.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-359)

Source: [isocline.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-355) · [isocline.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-522) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:522 (isocline: ic_term_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-522) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_29f3f8112c79c04e"></a>
## `ic_term_italic`

Set text attribute to italic.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables italic text and false disables it. † |

```c
void ic_term_italic ( bool enable )
```

**Native result:** `void`.

**Call shape [`ic_term_italic`](../ui.lm2#L11947):**

```lm2
ui\terminal\isocline\ic_term_italic(input_enable)
```

**C implementation:** [isocline.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-430)

Source: [isocline.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-554) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936) · [isocline.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-555) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:555 (isocline: ic_term_italic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-555) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)


<a id="method-capi_fd31b148a34a0d13"></a>
## `ic_term_reset`

Reset the text attributes.

### Arguments

No arguments.

```c
void ic_term_reset ( void )
```

**Native result:** `void`.

**Call shape [`ic_term_reset`](../ui.lm2#L12041):**

```lm2
ui\terminal\isocline\ic_term_reset()
```

**C implementation:** [isocline.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-402)

Source: [isocline.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-568) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998) · [isocline.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-569) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:569 (isocline: ic_term_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-569) · [LMX adapter: ui.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11998)


<a id="method-capi_e1e6569a5de43718"></a>
## `ic_term_reverse`

Set text attribute to reverse video.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables reversed foreground and background colours and false disables it. † |

```c
void ic_term_reverse ( bool enable )
```

**Native result:** `void`.

**Call shape [`ic_term_reverse`](../ui.lm2#L11953):**

```lm2
ui\terminal\isocline\ic_term_reverse(input_enable)
```

**C implementation:** [isocline.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-435)

Source: [isocline.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-557) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936) · [isocline.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-558) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:558 (isocline: ic_term_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-558) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)


<a id="method-capi_9f547aee30db0611"></a>
## `ic_term_style`

Set text attributes from a style.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @char` | Named style or style specification applied to the selected text. † |

```c
void ic_term_style ( const char * style )
```

**Native result:** `void`.

**Call shape [`ic_term_style`](../ui.lm2#L11301):**

```lm2
ui\terminal\isocline\ic_term_style(input_style)
```

**C implementation:** [isocline.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-408)

Source: [isocline.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-545) · [LMX adapter: ui.lm2:11296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11296) · [isocline.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-546) · [LMX adapter: ui.lm2:11296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11296)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:546 (isocline: ic_term_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-546) · [LMX adapter: ui.lm2:11296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11296)


<a id="method-capi_726446a333202550"></a>
## `ic_term_underline`

Set text attribute to underline.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables underlined text and false disables it. † |

```c
void ic_term_underline ( bool enable )
```

**Native result:** `void`.

**Call shape [`ic_term_underline`](../ui.lm2#L11959):**

```lm2
ui\terminal\isocline\ic_term_underline(input_enable)
```

**C implementation:** [isocline.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-425)

Source: [isocline.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-551) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936) · [isocline.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-552) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:552 (isocline: ic_term_underline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-552) · [LMX adapter: ui.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11936)


<a id="method-capi_642ef950c2bf7970"></a>
## `ic_term_vwritef`

Write a formatted string to the console.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string used to compose terminal output. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void ic_term_vwritef ( const char * fmt , va_list args )
```

**Native result:** `void`.

**Call shape [`ic_term_vwritef`](../ui.lm2#L11606):**

```lm2
ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
```

**C implementation:** [isocline.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-396)

Source: [isocline.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-542) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599) · [isocline.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-543) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:543 (isocline: ic_term_vwritef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-543) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599)


<a id="method-capi_4b36eaa0e0460bc7"></a>
## `ic_term_write`

Write a string to the console (and process CSI escape sequences).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text to write to the terminal. † |

```c
void ic_term_write ( const char * s )
```

**Native result:** `void`.

**Call shape [`ic_term_write`](../ui.lm2#L11275):**

```lm2
ui\terminal\isocline\ic_term_write(input_s)
```

**C implementation:** [isocline.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-377)

Source: [isocline.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-531) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259) · [isocline.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-532) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:532 (isocline: ic_term_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-532) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)


<a id="method-capi_e01127a75d27b729"></a>
## `ic_term_writef`

Write a formatted string to the console. (and process CSI escape sequences)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string used to compose terminal output. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void ic_term_writef ( const char * fmt , ... )
```

**Native result:** `void`.

**Call form `ic_term_writef`:** variadic arguments require a finite typed specialization

**C implementation:** [isocline.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-389)

Source: [isocline.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-538) · [LMX description: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134) · [isocline.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-540) · [LMX description: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:540 (isocline: ic_term_writef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-540) · [LMX description: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=en#line-134)


<a id="method-capi_1e4f6762a2e26e9d"></a>
## `ic_term_writeln`

Write a string to the console and end with a newline (and process CSI escape sequences).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Text to write to the terminal. † |

```c
void ic_term_writeln ( const char * s )
```

**Native result:** `void`.

**Call shape [`ic_term_writeln`](../ui.lm2#L11281):**

```lm2
ui\terminal\isocline\ic_term_writeln(input_s)
```

**C implementation:** [isocline.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-383)

Source: [isocline.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-534) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259) · [isocline.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-536) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:536 (isocline: ic_term_writeln)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-536) · [LMX adapter: ui.lm2:11259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11259)


<a id="method-capi_204c76298c197590"></a>
## `ic_vprintf`

Print formatted with bbcode markup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void ic_vprintf ( const char * fmt , va_list args )
```

**Native result:** `void`.

**Call shape [`ic_vprintf`](../ui.lm2#L11613):**

```lm2
ui\terminal\isocline\ic_vprintf(input_fmt input_args)
```

<details>
<summary>Details from the library documentation</summary>

see: ic_print

</details>

**C implementation:** [isocline.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-118)

Source: [isocline.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-102) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599) · [isocline.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-104) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [C source: isocline.h:104 (isocline: ic_vprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=en#line-104) · [LMX adapter: ui.lm2:11599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-11599)
