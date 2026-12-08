# text_hash_extra:isocline — method reference

Pinned source version: `1.1.0`. License: MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_21b85d747195a51c"></a>
## `ic_add_completion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const_char_ptr` | Replacement text inserted when the user accepts this completion. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )
```

In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape [`ic_add_completion`](../ui.lm2#L11827):**

```lm2
ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-274)

Source: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)


<a id="method-capi_786036d83e0e4089"></a>
## `ic_add_completion_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const_char_ptr` | Replacement text inserted when the user accepts this completion. † |
| `display` | `const_char_ptr` | Optional menu label shown instead of the literal completion text. † |
| `help` | `const_char_ptr` | Explanatory help displayed alongside the completion candidate. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )
```

In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape [`ic_add_completion_ex`](../ui.lm2#L11867):**

```lm2
ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-278)

Source: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)


<a id="method-capi_9e8bb2abb1549007"></a>
## `ic_add_completion_prim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `completion` | `const_char_ptr` | Replacement text inserted when the user accepts this completion. † |
| `display` | `const_char_ptr` | Optional menu label shown instead of the literal completion text. † |
| `help` | `const_char_ptr` | Explanatory help displayed alongside the completion candidate. † |
| `delete_before` | `long` | Number of input bytes before the cursor replaced by the completion. † |
| `delete_after` | `long` | Number of input bytes after the cursor replaced by the completion. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )
```

Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape [`ic_add_completion_prim`](../ui.lm2#L11891):**

```lm2
ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-282)

Source: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completion_prim](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)


<a id="method-capi_74fe044a4c08fee3"></a>
## `ic_add_completions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const_char_ptr` | Input prefix for which matching completion candidates are requested. † |
| `completions` | `const_char_ptr_ptr` | Zero-terminated array of candidate completion strings. † |

**LMX result type:** `native_bool`.

```c
bool ic_add_completions ( ic_completion_env_t * cenv , const char * prefix , const char * * completions )
```

In a completion callback (usually from ic_complete_word()), use this function to add completions. The `completions` array should be terminated with a NULL element, and all elements are added as completions if they start with `prefix`.

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

-------------------------------------------------------------
Completer functions
-------------------------------------------------------------

**Native result:** `bool`.

**Call shape [`ic_add_completions`](../ui.lm2#L11908):**

```lm2
ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-265)

Source: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191) · [isocline.h:197](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_add_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)


<a id="method-capi_f93fe91368a8df4e"></a>
## `ic_async_stop`

### Arguments

No arguments.

**LMX result type:** `native_bool`.

```c
bool ic_async_stop ( void )
```

------------------------------------------------------------- Interface -------------------------------------------------------------

**Native result:** `bool`.

**Call shape [`ic_async_stop`](../ui.lm2#L12152):**

```lm2
ui\terminal\isocline\ic_async_stop()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-153)

Source: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_async_stop](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)


<a id="method-capi_431c8368cb0a34c1"></a>
## `ic_char_is_digit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_digit ( const char * s , long len )
```

Convenience: character class for digits (`[0-9]`).

**Native result:** `bool`.

**Call shape [`ic_char_is_digit`](../ui.lm2#L11604):**

```lm2
ui\terminal\isocline\ic_char_is_digit(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-977)

Source: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479) · [isocline.h:480](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_digit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)


<a id="method-capi_4f68658d91d0157b"></a>
## `ic_char_is_filename_letter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_filename_letter ( const char * s , long len )
```

Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

Convenience: character class for filename letters (`[^ \t\r\n`@$><=;|&{(]`).

**Native result:** `bool`.

**Call shape [`ic_char_is_filename_letter`](../ui.lm2#L11611):**

```lm2
ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1005)

Source: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488) · [isocline.h:489](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_filename_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)


<a id="method-capi_383867abf4cdf41d"></a>
## `ic_char_is_hexdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_hexdigit ( const char * s , long len )
```

Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

**Native result:** `bool`.

**Call shape [`ic_char_is_hexdigit`](../ui.lm2#L11618):**

```lm2
ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-984)

Source: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482) · [isocline.h:483](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_hexdigit](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)


<a id="method-capi_10c607ac1a8c31d5"></a>
## `ic_char_is_idletter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_idletter ( const char * s , long len )
```

Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

**Native result:** `bool`.

**Call shape [`ic_char_is_idletter`](../ui.lm2#L11625):**

```lm2
ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-998)

Source: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485) · [isocline.h:486](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_idletter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)


<a id="method-capi_b92b4ce8654985ba"></a>
## `ic_char_is_letter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_letter ( const char * s , long len )
```

Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

**Native result:** `bool`.

**Call shape [`ic_char_is_letter`](../ui.lm2#L11632):**

```lm2
ui\terminal\isocline\ic_char_is_letter(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-991)

Source: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476) · [isocline.h:477](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_letter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)


<a id="method-capi_e821a131fb52d595"></a>
## `ic_char_is_nonseparator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_nonseparator ( const char * s , long len )
```

Convenience: character class for non-separators.

**Native result:** `bool`.

**Call shape [`ic_char_is_nonseparator`](../ui.lm2#L11639):**

```lm2
ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-971)

Source: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473) · [isocline.h:474](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_nonseparator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)


<a id="method-capi_179df7be17a1b099"></a>
## `ic_char_is_nonwhite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_nonwhite ( const char * s , long len )
```

Convenience: character class for non-whitespace `[^ \t\r\n]`.

**Native result:** `bool`.

**Call shape [`ic_char_is_nonwhite`](../ui.lm2#L11646):**

```lm2
ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-959)

Source: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465) · [isocline.h:466](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_nonwhite](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)


<a id="method-capi_d86adefe37be8572"></a>
## `ic_char_is_separator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_separator ( const char * s , long len )
```

Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

Convenience: character class for separators `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

**Native result:** `bool`.

**Call shape [`ic_char_is_separator`](../ui.lm2#L11654):**

```lm2
ui\terminal\isocline\ic_char_is_separator(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-964)

Source: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468) · [isocline.h:471](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_separator](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)


<a id="method-capi_d8ef1e0e6a226db6"></a>
## `ic_char_is_white`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 bytes of the character being classified. † |
| `len` | `long` | Byte length of the UTF-8 character being classified. † |

**LMX result type:** `native_bool`.

```c
bool ic_char_is_white ( const char * s , long len )
```

Convenience: character class for whitespace `[ \t\r\n]`.

**Native result:** `bool`.

**Call shape [`ic_char_is_white`](../ui.lm2#L11661):**

```lm2
ui\terminal\isocline\ic_char_is_white(input_s input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-952)

Source: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462) · [isocline.h:463](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_char_is_white](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)


<a id="method-capi_5905a580de9b7c96"></a>
## `ic_complete_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const_char_ptr` | Input prefix for which matching completion candidates are requested. † |
| `dir_separator` | `char` | Separator appended after a completed directory name, or zero to append none. † |
| `roots` | `const_char_ptr` | Semicolon-separated root-directory list, or null for the current directory. † |
| `extensions` | `const_char_ptr` | Semicolon-separated allowed-extension list, or null to accept every extension. † |

```c
void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )
```

Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

**Native result:** `void`.

**Call shape [`ic_complete_filename`](../ui.lm2#L11848):**

```lm2
ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completers.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-673)

Source: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_filename](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)


<a id="method-capi_5c5092158630d737"></a>
## `ic_complete_qword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const_char_ptr` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `@ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |

```c
void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

**Native result:** `void`.

see: ic_complete_quoted_word() to customize the word boundary, quotes etc.

**Call shape [`ic_complete_qword`](../ui.lm2#L11949):**

```lm2
ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completers.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-126)

Source: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_qword](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)


<a id="method-capi_348e806bef8cd59e"></a>
## `ic_complete_qword_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const_char_ptr` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |
| `escape_char` | `char` | Character used to escape special characters in a quoted completion word. † |
| `quote_chars` | `const_char_ptr` | Set of quotation characters recognized around a completion word. † |

```c
void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )
```

Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

**Native result:** `void`.

see: ic_complete_word() which uses the default values for `non_word_chars`, `quote_chars` and `\` for escape characters.

**Call shape [`ic_complete_qword_ex`](../ui.lm2#L11931):**

```lm2
ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_qword_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)


<a id="method-capi_1d78493910db1d65"></a>
## `ic_complete_word`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `prefix` | `const_char_ptr` | Input prefix for which matching completion candidates are requested. † |
| `fun` | `@ic_completer_fun_t` | User callback that produces completions for the current extracted word. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Character-class callback defining which UTF-8 characters belong to a completion word. † |

```c
void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

**Native result:** `void`.

see: ic_complete_qword() for completing quoted and escaped tokens.

**Call shape [`ic_complete_word`](../ui.lm2#L11961):**

```lm2
ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=en#line-40)

Source: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_complete_word](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)


<a id="method-capi_629408f068cd8c4f"></a>
## `ic_completion_arg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@const_ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `@`.

```c
void * ic_completion_arg ( const ic_completion_env_t * cenv )
```

Get the completion argument passed to `ic_set_completer`.

**Native result:** `void *`.

**Call shape [`ic_completion_arg`](../ui.lm2#L12235):**

```lm2
ui\terminal\isocline\ic_completion_arg(input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-157)

Source: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_completion_arg](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)


<a id="method-capi_2ba5b3b835203e44"></a>
## `ic_completion_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |
| `cursor` | `@long` | Receives the current cursor position within the completion input. † |

**LMX result type:** `const_char_ptr`.

```c
const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )
```

**Native result:** `const char *`.

**Call form `ic_completion_input`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_completion_input](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)


<a id="method-capi_8b28f10be45f8b3b"></a>
## `ic_enable_auto_tab`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic completion after an unambiguous result and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_auto_tab ( bool enable )
```

Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_auto_tab`](../ui.lm2#L12017):**

```lm2
ui\terminal\isocline\ic_enable_auto_tab(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-225)

Source: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_auto_tab](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)


<a id="method-capi_80c8c2b51174a179"></a>
## `ic_enable_beep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables the audible terminal bell and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_beep ( bool enable )
```

Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_beep`](../ui.lm2#L12024):**

```lm2
ui\terminal\isocline\ic_enable_beep(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-190)

Source: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_beep](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)


<a id="method-capi_e8b4777b3c3a90ca"></a>
## `ic_enable_brace_insertion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic insertion of matching closing braces and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_brace_insertion ( bool enable )
```

Enable automatic brace insertion (enabled by default).

**Native result:** `bool`.

**Call shape [`ic_enable_brace_insertion`](../ui.lm2#L12030):**

```lm2
ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-300)

Source: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_brace_insertion](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)


<a id="method-capi_15dd6f79bd8d6688"></a>
## `ic_enable_brace_matching`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables visual highlighting of matching braces and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_brace_matching ( bool enable )
```

Enable highlighting of matching braces (and error highlight unmatched braces).`

**Native result:** `bool`.

**Call shape [`ic_enable_brace_matching`](../ui.lm2#L12036):**

```lm2
ui\terminal\isocline\ic_enable_brace_matching(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-281)

Source: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_brace_matching](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)


<a id="method-capi_24d07236d0cdd56d"></a>
## `ic_enable_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables coloured terminal output and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_color ( bool enable )
```

Disable or enable color output (enabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_color`](../ui.lm2#L12042):**

```lm2
ui\terminal\isocline\ic_enable_color(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-195)

Source: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_color](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)


<a id="method-capi_622cbac067f022e1"></a>
## `ic_enable_completion_preview`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables preview of the selected completion in the edited line and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_completion_preview ( bool enable )
```

Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_completion_preview`](../ui.lm2#L12048):**

```lm2
ui\terminal\isocline\ic_enable_completion_preview(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-232)

Source: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_completion_preview](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)


<a id="method-capi_2a95c471382a3a05"></a>
## `ic_enable_highlight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables syntax highlighting of the edited input and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_highlight ( bool enable )
```

Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_highlight`](../ui.lm2#L12055):**

```lm2
ui\terminal\isocline\ic_enable_highlight(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-267)

Source: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)


<a id="method-capi_2322d43fc14d4e73"></a>
## `ic_enable_hint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables inline completion hints and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_hint ( bool enable )
```

Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

**Result:** the previous setting.

**Call shape [`ic_enable_hint`](../ui.lm2#L12062):**

```lm2
ui\terminal\isocline\ic_enable_hint(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-246)

Source: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_hint](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)


<a id="method-capi_a2e86ada4ec39d1c"></a>
## `ic_enable_history_duplicates`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables duplicate entries in the command history and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_history_duplicates ( bool enable )
```

Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_history_duplicates`](../ui.lm2#L12068):**

```lm2
ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-200)

Source: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_history_duplicates](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)


<a id="method-capi_dfc58e9acc2bffe6"></a>
## `ic_enable_inline_help`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables inline help for completion candidates and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_inline_help ( bool enable )
```

Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

**Result:** the previous setting.

**Call shape [`ic_enable_inline_help`](../ui.lm2#L12076):**

```lm2
ui\terminal\isocline\ic_enable_inline_help(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-274)

Source: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_inline_help](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)


<a id="method-capi_422d348f9b1d291d"></a>
## `ic_enable_multiline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables multiline input editing and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_multiline ( bool enable )
```

Disable or enable multi-line input (enabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_multiline`](../ui.lm2#L12082):**

```lm2
ui\terminal\isocline\ic_enable_multiline(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-183)

Source: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_multiline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)


<a id="method-capi_98333dcc06c73619"></a>
## `ic_enable_multiline_indent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables automatic indentation of continuation lines and false disables it. † |

**LMX result type:** `native_bool`.

```c
bool ic_enable_multiline_indent ( bool enable )
```

Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

**Native result:** `bool`.

**Call shape [`ic_enable_multiline_indent`](../ui.lm2#L12089):**

```lm2
ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-239)

Source: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_enable_multiline_indent](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)


<a id="method-capi_687bed36b02f2175"></a>
## `ic_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory returned by isocline allocation or line-reading functions to release. † |

```c
void ic_free ( void * p )
```

Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

**Native result:** `void`.

**Call shape [`ic_free`](../ui.lm2#L12208):**

```lm2
ui\terminal\isocline\ic_free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-334)

Source: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_free](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)


<a id="method-capi_5f0f01bf97f0d71a"></a>
## `ic_get_continuation_prompt_marker`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * ic_get_continuation_prompt_marker ( void )
```

Get the current continuation prompt marker.

**Native result:** `const char *`.

**Call shape [`ic_get_continuation_prompt_marker`](../ui.lm2#L12126):**

```lm2
ui\terminal\isocline\ic_get_continuation_prompt_marker()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-173)

Source: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_get_continuation_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)


<a id="method-capi_2b0d81eabe873216"></a>
## `ic_get_prompt_marker`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * ic_get_prompt_marker ( void )
```

Get the current prompt marker.

**Native result:** `const char *`.

**Call shape [`ic_get_prompt_marker`](../ui.lm2#L12132):**

```lm2
ui\terminal\isocline\ic_get_prompt_marker()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-168)

Source: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_get_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)


<a id="method-capi_997c2493e3e5d4c7"></a>
## `ic_has_completions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@const_ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `native_bool`.

```c
bool ic_has_completions ( const ic_completion_env_t * cenv )
```

Do we have already some completions?

**Native result:** `bool`.

**Call shape [`ic_has_completions`](../ui.lm2#L12219):**

```lm2
ui\terminal\isocline\ic_has_completions(input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-161)

Source: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_has_completions](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)


<a id="method-capi_9741ce80f92e34e8"></a>
## `ic_highlight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Highlighting environment associating style spans with the current edited input. † |
| `pos` | `long` | Starting input position of the text span to style. † |
| `count` | `long` | Number of input positions covered by the style span. † |
| `style` | `const_char_ptr` | Named style or style specification applied to the selected text. † |

```c
void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )
```

Set the style of characters starting at position `pos`.

**Native result:** `void`.

**Call shape [`ic_highlight`](../ui.lm2#L11993):**

```lm2
ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [highlight.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-106)

Source: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_highlight](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)


<a id="method-capi_d7f50b7bf1ecd77c"></a>
## `ic_highlight_formatted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Highlighting environment associating style spans with the current edited input. † |
| `input` | `const_char_ptr` | Original edited text whose characters must match the formatted version after tags are removed. † |
| `formatted` | `const_char_ptr` | The same input text annotated with bbcode style tags. † |

```c
void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )
```

Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

**Native result:** `void`.

**Call shape [`ic_highlight_formatted`](../ui.lm2#L11977):**

```lm2
ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [highlight.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=en#line-111)

Source: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_highlight_formatted](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)


<a id="method-capi_500d39e44a73e125"></a>
## `ic_history_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `entry` | `const_char_ptr` | Input line added to the editable command history. † |

```c
void ic_history_add ( const char * entry )
```

Add an entry to the history

**Native result:** `void`.

**Call shape [`ic_history_add`](../ui.lm2#L11357):**

```lm2
ui\terminal\isocline\ic_history_add(input_entry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-215)

Source: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_add](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)


<a id="method-capi_abff5f08250e384c"></a>
## `ic_history_clear`

### Arguments

No arguments.

```c
void ic_history_clear ( void )
```

Clear the history.

**Native result:** `void`.

**Call shape [`ic_history_clear`](../ui.lm2#L12160):**

```lm2
ui\terminal\isocline\ic_history_clear()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-220)

Source: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_clear](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)


<a id="method-capi_7421b425a9a54bdf"></a>
## `ic_history_remove_last`

### Arguments

No arguments.

```c
void ic_history_remove_last ( void )
```

Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

**Native result:** `void`.

**Call shape [`ic_history_remove_last`](../ui.lm2#L12167):**

```lm2
ui\terminal\isocline\ic_history_remove_last()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-210)

Source: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_history_remove_last](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)


<a id="method-capi_657f2b3320c8eced"></a>
## `ic_init_custom_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `_malloc` | `@ic_malloc_fun_t` | Custom callback allocating a block of the requested byte size. † |
| `_realloc` | `@ic_realloc_fun_t` | Custom callback resizing a previously allocated block. † |
| `_free` | `@ic_free_fun_t` | Custom callback releasing a previously allocated block. † |

```c
void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )
```

Initialize with custom allocation functions. This must be called as the first function in a program!

**Native result:** `void`.

**Call form `ic_init_custom_alloc`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_init_custom_alloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)


<a id="method-capi_bfb5c7eccd0dffdb"></a>
## `ic_is_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |

**LMX result type:** `long`.

```c
long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )
```

Convenience: If this is a token start, return the length. Otherwise return 0.

Convenience: If this is a token start, returns the length (or <= 0 if not found).

**Native result:** `long`.

**Call shape [`ic_is_token`](../ui.lm2#L11697):**

```lm2
ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1012)

Source: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492) · [isocline.h:493](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_is_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)


<a id="method-capi_641e05dcd89c8be1"></a>
## `ic_istarts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text whose initial characters are compared with a prefix. † |
| `prefix` | `const_char_ptr` | Prefix text tested against the beginning of the input. † |

**LMX result type:** `native_bool`.

```c
bool ic_istarts_with ( const char * s , const char * prefix )
```

Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

**Native result:** `bool`.

**Call shape [`ic_istarts_with`](../ui.lm2#L11414):**

```lm2
ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [common.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-103)

Source: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_istarts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)


<a id="method-capi_5e2f6139bac65a1b"></a>
## `ic_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sz` | `size_t` | Number of bytes requested from the configured allocator. † |

**LMX result type:** `@`.

```c
void * ic_malloc ( size_t sz )
```

Allocate using the current memory allocator.

**Native result:** `void *`.

**Call shape [`ic_malloc`](../ui.lm2#L12246):**

```lm2
ui\terminal\isocline\ic_malloc(input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-339)

Source: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_malloc](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)


<a id="method-capi_6ec3857fc0d04bd9"></a>
## `ic_match_any_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |
| `tokens` | `const_char_ptr_ptr` | Zero-terminated array of candidate token strings. † |

**LMX result type:** `long`.

```c
long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )
```

Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

Convenience: Do any of the specified tokens match?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
Ensures not to match prefixes or suffixes.
E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0.

**Native result:** `long`.

**Call shape [`ic_match_any_token`](../ui.lm2#L11735):**

```lm2
ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1045)

Source: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502) · [isocline.h:506](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_match_any_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)


<a id="method-capi_d6fdec3a5dc59fb4"></a>
## `ic_match_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text inspected for a token beginning at the given position. † |
| `pos` | `long` | Starting position at which a token match is tested. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Character-class callback defining membership in a token. † |
| `token` | `const_char_ptr` | Token text to match at the selected position. † |

**LMX result type:** `long`.

```c
long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )
```

Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

Convenience: Does this match the specified token?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0.

**Native result:** `long`.

**Call shape [`ic_match_token`](../ui.lm2#L11716):**

```lm2
ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-1030)

Source: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495) · [isocline.h:499](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_match_token](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)


<a id="method-capi_9281e5076b28b044"></a>
## `ic_next_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 text in which the adjacent code-point boundary is located. † |
| `pos` | `long` | Current byte offset from which the adjacent UTF-8 boundary is sought. † |

**LMX result type:** `long`.

```c
long ic_next_char ( const char * s , long pos )
```

Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

**Native result:** `long`.

**Call shape [`ic_next_char`](../ui.lm2#L11674):**

```lm2
ui\terminal\isocline\ic_next_char(input_s input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-926)

Source: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_next_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)


<a id="method-capi_7bf81d9788fd6f6e"></a>
## `ic_prev_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | UTF-8 text in which the adjacent code-point boundary is located. † |
| `pos` | `long` | Current byte offset from which the adjacent UTF-8 boundary is sought. † |

**LMX result type:** `long`.

```c
long ic_prev_char ( const char * s , long pos )
```

------------------------------------------------------------- String helpers -------------------------------------------------------------

**Native result:** `long`.

**Call shape [`ic_prev_char`](../ui.lm2#L11682):**

```lm2
ui\terminal\isocline\ic_prev_char(input_s input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stringbuf.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=en#line-918)

Source: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_prev_char](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)


<a id="method-capi_9da3a00da448844b"></a>
## `ic_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text to write to the terminal. † |

```c
void ic_print ( const char * s )
```

**Native result:** `void`.

**Call shape [`ic_print`](../ui.lm2#L11429):**

```lm2
ui\terminal\isocline\ic_print(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-123)

Source: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_print](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)


<a id="method-capi_2e76b63a2d3af3e1"></a>
## `ic_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void ic_printf ( const char * fmt , ... )
```

Print formatted with bbcode markup.

**Native result:** `void`.

see: ic_print()

**Call form `ic_printf`:** variadic arguments require a finite typed specialization

**C implementation:** [isocline.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-111)

Source: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_printf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)


<a id="method-capi_8622c71372dcb45a"></a>
## `ic_println`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text to write to the terminal. † |

```c
void ic_println ( const char * s )
```

Print with bbcode markup ending with a newline.

**Native result:** `void`.

see: ic_print()

**Call shape [`ic_println`](../ui.lm2#L11435):**

```lm2
ui\terminal\isocline\ic_println(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-128)

Source: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_println](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)


<a id="method-capi_209ce23533dedb8d"></a>
## `ic_readline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_text` | `const_char_ptr` | The prompt text, can be NULL for the default (""). The displayed prompt becomes `prompt_text` followed by the `prompt_marker` ("> "). |

**LMX result type:** `@char`.

```c
char * ic_readline ( const char * prompt_text )
```

Read input from the user using rich editing abilities.

**Result:** the heap allocated input on succes, which should be `free`d by the caller.
Returns NULL on error, or if the user typed ctrl+d or ctrl+c.

If the standard input (`stdin`) has no editing capability
(like a dumb terminal (e.g. `TERM`=`dumb`), running in a debuggen, a pipe or redirected file, etc.)
the input is read directly from the input stream up to the
next line without editing capability.
See also `ic_set_prompt_marker`(), `ic_style_def`()

see: ic_set_prompt_marker(), ic_style_def()

**Call shape [`ic_readline`](../ui.lm2#L11392):**

```lm2
ui\terminal\isocline\ic_readline(input_prompt_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-58)

Source: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_readline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)


<a id="method-capi_3452f8f3be11817e"></a>
## `ic_readline_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_text` | `const_char_ptr` | Prompt text displayed before the editable input line. † |
| `completer` | `@ic_completer_fun_t` | Callback producing completion suggestions for this input line. † |
| `completer_arg` | `@` | Application context passed to the line's completion callback. † |
| `highlighter` | `@ic_highlight_fun_t` | Callback assigning syntax styles to the edited input. † |
| `highlighter_arg` | `@` | Application context passed to the line's highlighting callback. † |

**LMX result type:** `@char`.

```c
char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )
```

------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

**Native result:** `char *`.

**Call shape [`ic_readline_ex`](../ui.lm2#L11755):**

```lm2
ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-459)

Source: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_readline_ex](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)


<a id="method-capi_3393fa33dc42a126"></a>
## `ic_set_default_completer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `completer` | `@ic_completer_fun_t` | The completion function |
| `arg` | `@` | Argument passed to the `completer.` There can only be one default completion function, setting it again disables the previous one. The initial completer use `ic_complete_filename`. |

```c
void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )
```

Set the default completion handler.

**Native result:** `void`.

**Call shape [`ic_set_default_completer`](../ui.lm2#L11813):**

```lm2
ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-291)

Source: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_default_completer](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)


<a id="method-capi_8d62eb5031ab95ec"></a>
## `ic_set_default_highlighter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `highlighter` | `@ic_highlight_fun_t` | Callback assigning syntax styles to the edited input. † |
| `arg` | `@` | Application context passed to the default highlighting callback. † |

```c
void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )
```

Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

**Native result:** `void`.

**Call shape [`ic_set_default_highlighter`](../ui.lm2#L12005):**

```lm2
ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-327)

Source: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_default_highlighter](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)


<a id="method-capi_92c9323cfd89adde"></a>
## `ic_set_hint_delay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delay_ms` | `long` | Delay in milliseconds before a completion hint is shown. † |

**LMX result type:** `long`.

```c
long ic_set_hint_delay ( long delay_ms )
```

Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

**Native result:** `long`.

**Call shape [`ic_set_hint_delay`](../ui.lm2#L11569):**

```lm2
ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-253)

Source: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_hint_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)


<a id="method-capi_614d49baf463b821"></a>
## `ic_set_history`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | File path used to persist command history, or null for history kept only in memory. † |
| `max_entries` | `long` | Maximum number of command-history entries retained. † |

```c
void ic_set_history ( const char * fname , long max_entries )
```

**Native result:** `void`.

**Call shape [`ic_set_history`](../ui.lm2#L11592):**

```lm2
ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-205)

Source: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_history](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)


<a id="method-capi_a50a297a2d4013fe"></a>
## `ic_set_insertion_braces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `brace_pairs` | `const_char_ptr` | Paired opening and closing characters used for automatic insertion or matching. † |

```c
void ic_set_insertion_braces ( const char * brace_pairs )
```

Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

**Native result:** `void`.

**Call shape [`ic_set_insertion_braces`](../ui.lm2#L11342):**

```lm2
ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-307)

Source: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_insertion_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)


<a id="method-capi_80a212c5dc28c113"></a>
## `ic_set_matching_braces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `brace_pairs` | `const_char_ptr` | Paired opening and closing characters used for automatic insertion or matching. † |

```c
void ic_set_matching_braces ( const char * brace_pairs )
```

Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

**Native result:** `void`.

**Call shape [`ic_set_matching_braces`](../ui.lm2#L11348):**

```lm2
ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-288)

Source: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_matching_braces](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)


<a id="method-capi_d8d999215646486a"></a>
## `ic_set_prompt_marker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt_marker` | `const_char_ptr` | Marker shown with the first line's input prompt. † |
| `continuation_prompt_marker` | `const_char_ptr` | Marker shown for continuation lines in multiline input. † |

```c
void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )
```

**Native result:** `void`.

**Call shape [`ic_set_prompt_marker`](../ui.lm2#L11376):**

```lm2
ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-178)

Source: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_prompt_marker](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)


<a id="method-capi_6c5fcf7acf42bfcd"></a>
## `ic_set_tty_esc_delay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `initial_delay_ms` | `long` | Millisecond timeout after an initial escape byte while waiting for a terminal key sequence. † |
| `followup_delay_ms` | `long` | Millisecond timeout for subsequent bytes of a terminal escape sequence. † |

```c
void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )
```

Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

**Native result:** `void`.

**Call shape [`ic_set_tty_esc_delay`](../ui.lm2#L11581):**

```lm2
ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-260)

Source: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_set_tty_esc_delay](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)


<a id="method-capi_687d1351069a49c0"></a>
## `ic_starts_with`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text whose initial characters are compared with a prefix. † |
| `prefix` | `const_char_ptr` | Prefix text tested against the beginning of the input. † |

**LMX result type:** `native_bool`.

```c
bool ic_starts_with ( const char * s , const char * prefix )
```

Convenience: does a string `s` starts with a given `prefix` ?

-------------------------------------------------------------
String matching
-------------------------------------------------------------

**Native result:** `bool`.

**Call shape [`ic_starts_with`](../ui.lm2#L11421):**

```lm2
ui\terminal\isocline\ic_starts_with(input_s input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=en#line-80)

Source: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455) · [isocline.h:456](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_starts_with](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)


<a id="method-capi_5c9430ea973b3a65"></a>
## `ic_stop_completing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cenv` | `@const_ic_completion_env_t` | Completion environment retaining the input, cursor, callback context and collected suggestions. † |

**LMX result type:** `native_bool`.

```c
bool ic_stop_completing ( const ic_completion_env_t * cenv )
```

Do we already have enough completions and should we return if possible? (for improved latency)

**Native result:** `bool`.

**Call shape [`ic_stop_completing`](../ui.lm2#L12225):**

```lm2
ui\terminal\isocline\ic_stop_completing(input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [completions.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=en#line-165)

Source: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_stop_completing](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)


<a id="method-capi_cbe84f70431e3246"></a>
## `ic_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated string copied with the configured isocline allocator. † |

**LMX result type:** `const_char_ptr`.

```c
const char * ic_strdup ( const char * s )
```

Duplicate a string using the current memory allocator.

**Native result:** `const char *`.

**Call shape [`ic_strdup`](../ui.lm2#L11402):**

```lm2
ui\terminal\isocline\ic_strdup(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-344)

Source: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_strdup](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)


<a id="method-capi_38e0ba10921e93bd"></a>
## `ic_style_close`

### Arguments

No arguments.

```c
void ic_style_close ( void )
```

End a global style.

**Native result:** `void`.

**Call shape [`ic_style_close`](../ui.lm2#L12173):**

```lm2
ui\terminal\isocline\ic_style_close()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-143)

Source: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_close](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)


<a id="method-capi_5f3f2441b053e3a5"></a>
## `ic_style_def`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style_name` | `const_char_ptr` | The name of the style. |
| `fmt` | `const_char_ptr` | The `fmt` string is the content of a tag and can contain other styles. This is very useful to theme the output of a program by assigning standard styles like `em` or `warning` etc. |

```c
void ic_style_def ( const char * style_name , const char * fmt )
```

Define or redefine a style.

**Native result:** `void`.

**Call shape [`ic_style_def`](../ui.lm2#L11459):**

```lm2
ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-133)

Source: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_def](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)


<a id="method-capi_b111cd99f579832a"></a>
## `ic_style_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Style specification opened for subsequent formatted text. † |

```c
void ic_style_open ( const char * fmt )
```

Start a global style that is only reset when calling a matching ic_style_close().

**Native result:** `void`.

**Call shape [`ic_style_open`](../ui.lm2#L11366):**

```lm2
ui\terminal\isocline\ic_style_open(input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-138)

Source: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_style_open](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)


<a id="method-capi_28cc46224cff211a"></a>
## `ic_term_bold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables bold text and false disables it. † |

```c
void ic_term_bold ( bool enable )
```

Set text attribute to bold.

**Native result:** `void`.

**Call shape [`ic_term_bold`](../ui.lm2#L12098):**

```lm2
ui\terminal\isocline\ic_term_bold(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-420)

Source: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_bold](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)


<a id="method-capi_3006fe08e240fc02"></a>
## `ic_term_color_ansi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `foreground` | `native_bool` | True selects the foreground colour and false selects the background colour. † |
| `color` | `int` | ANSI terminal palette colour index. † |

```c
void ic_term_color_ansi ( bool foreground , int color )
```

Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

**Native result:** `void`.

**Call shape [`ic_term_color_ansi`](../ui.lm2#L11787):**

```lm2
ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-440)

Source: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_color_ansi](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)


<a id="method-capi_e466eb5c034acf7b"></a>
## `ic_term_color_rgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `foreground` | `native_bool` | True selects the foreground colour and false selects the background colour. † |
| `color` | `uint32_t` | RGB colour packed into a 24-bit value. † |

```c
void ic_term_color_rgb ( bool foreground , uint32_t color )
```

Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

**Native result:** `void`.

**Call shape [`ic_term_color_rgb`](../ui.lm2#L11800):**

```lm2
ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-447)

Source: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_color_rgb](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)


<a id="method-capi_e446d263db9c2f4d"></a>
## `ic_term_done`

### Arguments

No arguments.

```c
void ic_term_done ( void )
```

Call this when done with the terminal functions.

**Native result:** `void`.

**Call shape [`ic_term_done`](../ui.lm2#L12179):**

```lm2
ui\terminal\isocline\ic_term_done()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-365)

Source: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_done](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)


<a id="method-capi_a173d8b3151bc214"></a>
## `ic_term_flush`

### Arguments

No arguments.

```c
void ic_term_flush ( void )
```

Flush the terminal output. (happens automatically on newline characters ('\n') as well).

**Native result:** `void`.

**Call shape [`ic_term_flush`](../ui.lm2#L12185):**

```lm2
ui\terminal\isocline\ic_term_flush()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-371)

Source: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_flush](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)


<a id="method-capi_fbf6ed1ab4f53088"></a>
## `ic_term_get_color_bits`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int ic_term_get_color_bits ( void )
```

Get the palette used by the terminal: This is usually initialized from the COLORTERM environment variable. The possible values of COLORTERM for each palette are given in parenthesis.

- 1: monochrome (`monochrome`)
- 3: old ANSI terminal with 8 colors, using bold for bright (`8color`/`3bit`)
- 4: regular ANSI terminal with 16 colors.     (`16color`/`4bit`)
- 8: terminal with ANSI 256 color palette.     (`256color`/`8bit`)
- 24: true-color terminal with full RGB colors. (`truecolor`/`24bit`/`direct`)

**Native result:** `int`.

**Call shape [`ic_term_get_color_bits`](../ui.lm2#L12142):**

```lm2
ui\terminal\isocline\ic_term_get_color_bits()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-414)

Source: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_get_color_bits](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)


<a id="method-capi_3957c08faa95c2f2"></a>
## `ic_term_init`

### Arguments

No arguments.

```c
void ic_term_init ( void )
```

------------------------------------------------------------- Terminal -------------------------------------------------------------

**Native result:** `void`.

**Call shape [`ic_term_init`](../ui.lm2#L12192):**

```lm2
ui\terminal\isocline\ic_term_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-359)

Source: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_init](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)


<a id="method-capi_29f3f8112c79c04e"></a>
## `ic_term_italic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables italic text and false disables it. † |

```c
void ic_term_italic ( bool enable )
```

Set text attribute to italic.

**Native result:** `void`.

**Call shape [`ic_term_italic`](../ui.lm2#L12104):**

```lm2
ui\terminal\isocline\ic_term_italic(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-430)

Source: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_italic](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)


<a id="method-capi_fd31b148a34a0d13"></a>
## `ic_term_reset`

### Arguments

No arguments.

```c
void ic_term_reset ( void )
```

Reset the text attributes.

**Native result:** `void`.

**Call shape [`ic_term_reset`](../ui.lm2#L12198):**

```lm2
ui\terminal\isocline\ic_term_reset()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [isocline.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-402)

Source: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_reset](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)


<a id="method-capi_e1e6569a5de43718"></a>
## `ic_term_reverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables reversed foreground and background colours and false disables it. † |

```c
void ic_term_reverse ( bool enable )
```

Set text attribute to reverse video.

**Native result:** `void`.

**Call shape [`ic_term_reverse`](../ui.lm2#L12110):**

```lm2
ui\terminal\isocline\ic_term_reverse(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-435)

Source: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_reverse](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)


<a id="method-capi_9f547aee30db0611"></a>
## `ic_term_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const_char_ptr` | Named style or style specification applied to the selected text. † |

```c
void ic_term_style ( const char * style )
```

Set text attributes from a style.

**Native result:** `void`.

**Call shape [`ic_term_style`](../ui.lm2#L11468):**

```lm2
ui\terminal\isocline\ic_term_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-408)

Source: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_style](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)


<a id="method-capi_726446a333202550"></a>
## `ic_term_underline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enable` | `native_bool` | True enables underlined text and false disables it. † |

```c
void ic_term_underline ( bool enable )
```

Set text attribute to underline.

**Native result:** `void`.

**Call shape [`ic_term_underline`](../ui.lm2#L12116):**

```lm2
ui\terminal\isocline\ic_term_underline(input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-425)

Source: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_underline](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)


<a id="method-capi_642ef950c2bf7970"></a>
## `ic_term_vwritef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string used to compose terminal output. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void ic_term_vwritef ( const char * fmt , va_list args )
```

Write a formatted string to the console.

**Native result:** `void`.

**Call shape [`ic_term_vwritef`](../ui.lm2#L11767):**

```lm2
ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-396)

Source: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_vwritef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)


<a id="method-capi_4b36eaa0e0460bc7"></a>
## `ic_term_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text to write to the terminal. † |

```c
void ic_term_write ( const char * s )
```

Write a string to the console (and process CSI escape sequences).

**Native result:** `void`.

**Call shape [`ic_term_write`](../ui.lm2#L11441):**

```lm2
ui\terminal\isocline\ic_term_write(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-377)

Source: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_write](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)


<a id="method-capi_e01127a75d27b729"></a>
## `ic_term_writef`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string used to compose terminal output. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void ic_term_writef ( const char * fmt , ... )
```

Write a formatted string to the console. (and process CSI escape sequences)

**Native result:** `void`.

**Call form `ic_term_writef`:** variadic arguments require a finite typed specialization

**C implementation:** [isocline.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-389)

Source: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_writef](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)


<a id="method-capi_1e4f6762a2e26e9d"></a>
## `ic_term_writeln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Text to write to the terminal. † |

```c
void ic_term_writeln ( const char * s )
```

Write a string to the console and end with a newline (and process CSI escape sequences).

**Native result:** `void`.

**Call shape [`ic_term_writeln`](../ui.lm2#L11447):**

```lm2
ui\terminal\isocline\ic_term_writeln(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-383)

Source: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_term_writeln](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)


<a id="method-capi_204c76298c197590"></a>
## `ic_vprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

```c
void ic_vprintf ( const char * fmt , va_list args )
```

Print formatted with bbcode markup.

**Native result:** `void`.

see: ic_print

**Call shape [`ic_vprintf`](../ui.lm2#L11774):**

```lm2
ui\terminal\isocline\ic_vprintf(input_fmt input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [isocline.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=en#line-118)

Source: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Command-line interface](https://en.wikipedia.org/wiki/Command-line_interface) · [Repository: isocline: ic_vprintf](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)
