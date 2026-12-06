# text_hash_extra:isocline — method reference

Pinned source version: `1.1.0`. License: MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_21b85d747195a51c"></a>
## `ic_add_completion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `completion` | `const char *` | Parameter of the source C declaration. |

```c
bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )
```

In a completion callback (usually from ic_complete_word()), use this function to add a completion. (the completion string is copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_add_completion(cenv := input_cenv; completion := input_completion)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:175](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L175) · [isocline.h:180](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L180)


<a id="method-capi_786036d83e0e4089"></a>
## `ic_add_completion_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `completion` | `const char *` | Parameter of the source C declaration. |
| `display` | `const char *` | Parameter of the source C declaration. |
| `help` | `const char *` | Parameter of the source C declaration. |

```c
bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )
```

In a completion callback (usually from ic_complete_word()), use this function to add a completion. The `display` is used to display the completion in the completion menu, and `help` is displayed for hints for example. Both can be `NULL` for the default. (all are copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_add_completion_ex(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:182](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L182) · [isocline.h:189](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L189)


<a id="method-capi_9e8bb2abb1549007"></a>
## `ic_add_completion_prim`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `completion` | `const char *` | Parameter of the source C declaration. |
| `display` | `const char *` | Parameter of the source C declaration. |
| `help` | `const char *` | Parameter of the source C declaration. |
| `delete_before` | `long` | Parameter of the source C declaration. |
| `delete_after` | `long` | Parameter of the source C declaration. |

```c
bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )
```

Primitive completion, cannot be used with most transformers (like `ic_complete_word` and `ic_complete_qword`). When completed, `delete_before` _bytes_ are deleted before the cursor position, `delete_after` _bytes_ are deleted after the cursor, and finally `completion` is inserted. The `display` is used to display the completion in the completion menu, and `help` is displayed with hinting. Both `display` and `help` can be NULL. (all are copied by isocline and do not need to be preserved or allocated).

Returns `true` if the callback should continue trying to find more possible completions.
If `false` is returned, the callback should try to return and not add more completions (for improved latency).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_add_completion_prim(cenv := input_cenv; completion := input_completion; display := input_display; help := input_help; delete_before := input_delete_before; delete_after := input_delete_after)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:427](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L427) · [isocline.h:436](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L436)


<a id="method-capi_74fe044a4c08fee3"></a>
## `ic_add_completions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `completions` | `const char * *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
ui\terminal\isocline\ic_add_completions(cenv := input_cenv; prefix := input_prefix; completions := input_completions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [completions.c:261](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/completions.c#L261) · [isocline.h:191](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L191) · [isocline.h:197](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L197)


<a id="method-capi_f93fe91368a8df4e"></a>
## `ic_async_stop`

### Arguments

No arguments.

```c
bool ic_async_stop ( void )
```

------------------------------------------------------------- Interface -------------------------------------------------------------

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_async_stop()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.c:149](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L149) · [isocline.h:595](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L595)


<a id="method-capi_431c8368cb0a34c1"></a>
## `ic_char_is_digit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_digit ( const char * s , long len )
```

Convenience: character class for digits (`[0-9]`).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_digit(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:976](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L976) · [isocline.h:479](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L479) · [isocline.h:480](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L480)


<a id="method-capi_4f68658d91d0157b"></a>
## `ic_char_is_filename_letter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_filename_letter ( const char * s , long len )
```

Convenience: character class for filename letters (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

Convenience: character class for filename letters (`[^ \t\r\n`@$><=;|&{(]`).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_filename_letter(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:1004](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1004) · [isocline.h:488](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L488) · [isocline.h:489](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L489)


<a id="method-capi_383867abf4cdf41d"></a>
## `ic_char_is_hexdigit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_hexdigit ( const char * s , long len )
```

Convenience: character class for hexadecimal digits (`[A-Fa-f0-9]`).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_hexdigit(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:983](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L983) · [isocline.h:482](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L482) · [isocline.h:483](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L483)


<a id="method-capi_10c607ac1a8c31d5"></a>
## `ic_char_is_idletter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_idletter ( const char * s , long len )
```

Convenience: character class for identifier letters (`[A-Za-z0-9_-]` and any unicode > 0x80).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_idletter(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:997](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L997) · [isocline.h:485](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L485) · [isocline.h:486](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L486)


<a id="method-capi_b92b4ce8654985ba"></a>
## `ic_char_is_letter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_letter ( const char * s , long len )
```

Convenience: character class for letters (`[A-Za-z]` and any unicode > 0x80).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_letter(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:990](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L990) · [isocline.h:476](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L476) · [isocline.h:477](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L477)


<a id="method-capi_e821a131fb52d595"></a>
## `ic_char_is_nonseparator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_nonseparator ( const char * s , long len )
```

Convenience: character class for non-separators.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_nonseparator(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:970](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L970) · [isocline.h:473](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L473) · [isocline.h:474](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L474)


<a id="method-capi_179df7be17a1b099"></a>
## `ic_char_is_nonwhite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_nonwhite ( const char * s , long len )
```

Convenience: character class for non-whitespace `[^ \t\r\n]`.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_nonwhite(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:958](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L958) · [isocline.h:465](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L465) · [isocline.h:466](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L466)


<a id="method-capi_d86adefe37be8572"></a>
## `ic_char_is_separator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_separator ( const char * s , long len )
```

Convenience: character class for separators. (``[ \t\r\n,.;:/\\(){}\[\]]``.) This is used for word boundaries in isocline.

Convenience: character class for separators `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_separator(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:963](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L963) · [isocline.h:468](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L468) · [isocline.h:471](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L471)


<a id="method-capi_d8ef1e0e6a226db6"></a>
## `ic_char_is_white`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `len` | `long` | Parameter of the source C declaration. |

```c
bool ic_char_is_white ( const char * s , long len )
```

Convenience: character class for whitespace `[ \t\r\n]`.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_char_is_white(s := input_s; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:951](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L951) · [isocline.h:462](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L462) · [isocline.h:463](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L463)


<a id="method-capi_5905a580de9b7c96"></a>
## `ic_complete_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `dir_separator` | `char` | Parameter of the source C declaration. |
| `roots` | `const char *` | Parameter of the source C declaration. |
| `extensions` | `const char *` | Parameter of the source C declaration. |

```c
void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )
```

Complete a filename. Complete a filename given a semi-colon separated list of root directories `roots` and semi-colon separated list of possible extensions (excluding directories). If `roots` is NULL, the current directory is the root ("."). If `extensions` is NULL, any extension will match. Each root directory should _not_ end with a directory separator. If a directory is completed, the `dir_separator` is added at the end if it is not `0`. Usually the `dir_separator` is `/` but it can be set to `\\` on Windows systems. For example: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (This already uses ic_complete_quoted_word() so do not call it from inside a word handler).

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_complete_filename(cenv := input_cenv; prefix := input_prefix; dir_separator := input_dir_separator; roots := input_roots; extensions := input_extensions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:199](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L199) · [isocline.h:213](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L213)


<a id="method-capi_5c5092158630d737"></a>
## `ic_complete_qword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `fun` | `ic_completer_fun_t *` | Parameter of the source C declaration. |
| `is_word_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |

```c
void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Complete a quoted _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `prefix` passed to `fun` is modified to be unquoted and unescaped, and any results from `ic_add_completion` are automatically quoted and escaped again. For example, completing `hello world`, the `fun` always just completes `hel` or `hello w` to `hello world`, but depending on user input, it will complete as: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` with proper quotes and escapes. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used.

**Native result:** `void`.

see: ic_complete_quoted_word() to customize the word boundary, quotes etc.

**Call shape:**

```lm2
ui\terminal\isocline\ic_complete_qword(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:234](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L234) · [isocline.h:251](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L251)


<a id="method-capi_348e806bef8cd59e"></a>
## `ic_complete_qword_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `fun` | `ic_completer_fun_t` | Parameter of the source C declaration. |
| `is_word_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |
| `escape_char` | `char` | Parameter of the source C declaration. |
| `quote_chars` | `const char *` | Parameter of the source C declaration. |

```c
void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )
```

Complete a _word_. Calls the user provided function `fun` to complete while taking care of quotes and escape characters. Almost all user provided completers should use this function. The `is_word_char` is a set of characters that are part of a "word". Use NULL for the default (`&ic_char_is_nonseparator`). The `escape_char` is the escaping character, usually `\` but use 0 to not have escape characters. The `quote_chars` define the quotes, use NULL for the default `"\'\""` quotes.

**Native result:** `void`.

see: ic_complete_word() which uses the default values for `non_word_chars`, `quote_chars` and `\` for escape characters.

**Call shape:**

```lm2
ui\terminal\isocline\ic_complete_qword_ex(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char; escape_char := input_escape_char; quote_chars := input_quote_chars)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:255](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L255) · [isocline.h:262](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L262)


<a id="method-capi_1d78493910db1d65"></a>
## `ic_complete_word`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |
| `fun` | `ic_completer_fun_t *` | Parameter of the source C declaration. |
| `is_word_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |

```c
void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

Complete a _word_ (i.e. _token_). Calls the user provided function `fun` to complete on the current _word_. Almost all user provided completers should use this function. If `is_word_char` is NULL, the default `&ic_char_is_nonseparator` is used. The `prefix` passed to `fun` is modified to only contain the current word, and any results from `ic_add_completion` are automatically adjusted to replace that part. For example, on the input "hello w", a the user `fun` only gets `w` and can just complete with "world" resulting in "hello world" without needing to consider `delete_before` etc.

**Native result:** `void`.

see: ic_complete_qword() for completing quoted and escaped tokens.

**Call shape:**

```lm2
ui\terminal\isocline\ic_complete_word(cenv := input_cenv; prefix := input_prefix; fun := input_fun; is_word_char := input_is_word_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:222](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L222) · [isocline.h:231](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L231)


<a id="method-capi_629408f068cd8c4f"></a>
## `ic_completion_arg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `const ic_completion_env_t *` | Parameter of the source C declaration. |

```c
void * ic_completion_arg ( const ic_completion_env_t * cenv )
```

Get the completion argument passed to `ic_set_completer`.

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_completion_arg(cenv := input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:417](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L417) · [isocline.h:418](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L418)


<a id="method-capi_2ba5b3b835203e44"></a>
## `ic_completion_input`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `ic_completion_env_t *` | Parameter of the source C declaration. |
| `cursor` | `long *` | Parameter of the source C declaration. |

```c
const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )
```

**Native result:** `const char *`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:415](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L415)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b28f10be45f8b3b"></a>
## `ic_enable_auto_tab`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_auto_tab ( bool enable )
```

Disable or enable automatic tab completion after a completion to expand as far as possible if the completions are unique. (disabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_auto_tab(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:350](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L350) · [isocline.h:353](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L353)


<a id="method-capi_80c8c2b51174a179"></a>
## `ic_enable_beep`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_beep ( bool enable )
```

Disable or enable sound (enabled by default). A beep is used when tab cannot find any completion for example. Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_beep(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:337](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L337) · [isocline.h:340](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L340)


<a id="method-capi_e8b4777b3c3a90ca"></a>
## `ic_enable_brace_insertion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_brace_insertion ( bool enable )
```

Enable automatic brace insertion (enabled by default).

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_brace_insertion(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:395](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L395) · [isocline.h:396](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L396)


<a id="method-capi_15dd6f79bd8d6688"></a>
## `ic_enable_brace_matching`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_brace_matching ( bool enable )
```

Enable highlighting of matching braces (and error highlight unmatched braces).`

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_brace_matching(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:388](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L388) · [isocline.h:389](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L389)


<a id="method-capi_24d07236d0cdd56d"></a>
## `ic_enable_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_color ( bool enable )
```

Disable or enable color output (enabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_color(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:342](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L342) · [isocline.h:344](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L344)


<a id="method-capi_622cbac067f022e1"></a>
## `ic_enable_completion_preview`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_completion_preview ( bool enable )
```

Disable or enable preview of a completion selection (enabled by default) Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_completion_preview(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L355) · [isocline.h:357](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L357)


<a id="method-capi_2a95c471382a3a05"></a>
## `ic_enable_highlight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_highlight ( bool enable )
```

Disable or enable syntax highlighting (enabled by default). This applies regardless whether a syntax highlighter callback was set (`ic_set_highlighter`) Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_highlight(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:377](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L377) · [isocline.h:380](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L380)


<a id="method-capi_2322d43fc14d4e73"></a>
## `ic_enable_hint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_hint ( bool enable )
```

Disable or enable hinting (enabled by default) Shows a hint inline when there is a single possible completion.

**Result:** the previous setting.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_hint(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:369](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L369) · [isocline.h:372](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L372)


<a id="method-capi_a2e86ada4ec39d1c"></a>
## `ic_enable_history_duplicates`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_history_duplicates ( bool enable )
```

Disable or enable duplicate entries in the history (disabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_history_duplicates(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:346](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L346) · [isocline.h:348](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L348)


<a id="method-capi_dfc58e9acc2bffe6"></a>
## `ic_enable_inline_help`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_inline_help ( bool enable )
```

Disable or enable display of short help messages for history search etc. (full help is always dispayed when pressing F1 regardless of this setting)

**Result:** the previous setting.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_inline_help(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:364](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L364) · [isocline.h:367](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L367)


<a id="method-capi_422d348f9b1d291d"></a>
## `ic_enable_multiline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_multiline ( bool enable )
```

Disable or enable multi-line input (enabled by default). Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_multiline(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:333](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L333) · [isocline.h:335](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L335)


<a id="method-capi_98333dcc06c73619"></a>
## `ic_enable_multiline_indent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
bool ic_enable_multiline_indent ( bool enable )
```

Disable or enable automatic identation of continuation lines in multiline input so it aligns with the initial prompt. Returns the previous setting.

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_enable_multiline_indent(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:359](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L359) · [isocline.h:362](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L362)


<a id="method-capi_687bed36b02f2175"></a>
## `ic_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |

```c
void ic_free ( void * p )
```

Free a potentially custom alloc'd pointer (in particular, the result returned from `ic_readline`)

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_free(p := input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:612](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L612) · [isocline.h:613](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L613)


<a id="method-capi_5f0f01bf97f0d71a"></a>
## `ic_get_continuation_prompt_marker`

### Arguments

No arguments.

```c
const char * ic_get_continuation_prompt_marker ( void )
```

Get the current continuation prompt marker.

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_get_continuation_prompt_marker()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:330](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L330) · [isocline.h:331](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L331)


<a id="method-capi_2b0d81eabe873216"></a>
## `ic_get_prompt_marker`

### Arguments

No arguments.

```c
const char * ic_get_prompt_marker ( void )
```

Get the current prompt marker.

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_get_prompt_marker()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:327](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L327) · [isocline.h:328](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L328)


<a id="method-capi_997c2493e3e5d4c7"></a>
## `ic_has_completions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `const ic_completion_env_t *` | Parameter of the source C declaration. |

```c
bool ic_has_completions ( const ic_completion_env_t * cenv )
```

Do we have already some completions?

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_has_completions(cenv := input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:420](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L420) · [isocline.h:421](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L421)


<a id="method-capi_9741ce80f92e34e8"></a>
## `ic_highlight`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `henv` | `ic_highlight_env_t *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |
| `count` | `long` | Parameter of the source C declaration. |
| `style` | `const char *` | Parameter of the source C declaration. |

```c
void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )
```

Set the style of characters starting at position `pos`.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_highlight(henv := input_henv; pos := input_pos; count := input_count; style := input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:283](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L283) · [isocline.h:284](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L284)


<a id="method-capi_d7f50b7bf1ecd77c"></a>
## `ic_highlight_formatted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `henv` | `ic_highlight_env_t *` | Parameter of the source C declaration. |
| `input` | `const char *` | Parameter of the source C declaration. |
| `formatted` | `const char *` | Parameter of the source C declaration. |

```c
void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )
```

Experimental: Convenience function for highlighting with bbcodes. Can be called in a `ic_highlight_fun_t` callback to colorize the `input` using the the provided `formatted` input that is the styled `input` with bbcodes. The content of `formatted` without bbcode tags should match `input` exactly.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_highlight_formatted(henv := input_henv; input := input_input; formatted := input_formatted)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:290](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L290) · [isocline.h:294](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L294)


<a id="method-capi_500d39e44a73e125"></a>
## `ic_history_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `entry` | `const char *` | Parameter of the source C declaration. |

```c
void ic_history_add ( const char * entry )
```

Add an entry to the history

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_history_add(entry := input_entry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:140](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L140) · [isocline.h:141](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L141)


<a id="method-capi_abff5f08250e384c"></a>
## `ic_history_clear`

### Arguments

No arguments.

```c
void ic_history_clear ( void )
```

Clear the history.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_history_clear()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:137](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L137) · [isocline.h:138](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L138)


<a id="method-capi_7421b425a9a54bdf"></a>
## `ic_history_remove_last`

### Arguments

No arguments.

```c
void ic_history_remove_last ( void )
```

Remove the last entry in the history. The last returned input from ic_readline() is automatically added to the history; this function removes it.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_history_remove_last()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:133](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L133) · [isocline.h:135](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L135)


<a id="method-capi_657f2b3320c8eced"></a>
## `ic_init_custom_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `_malloc` | `ic_malloc_fun_t *` | Parameter of the source C declaration. |
| `_realloc` | `ic_realloc_fun_t *` | Parameter of the source C declaration. |
| `_free` | `ic_free_fun_t *` | Parameter of the source C declaration. |

```c
void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )
```

Initialize with custom allocation functions. This must be called as the first function in a program!

**Native result:** `void`.

**Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [isocline.h:608](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L608) · [isocline.h:610](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L610)


<a id="method-capi_bfb5c7eccd0dffdb"></a>
## `ic_is_token`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |
| `is_token_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |

```c
long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )
```

Convenience: If this is a token start, return the length. Otherwise return 0.

Convenience: If this is a token start, returns the length (or <= 0 if not found).

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_is_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:1011](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1011) · [isocline.h:492](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L492) · [isocline.h:493](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L493)


<a id="method-capi_641e05dcd89c8be1"></a>
## `ic_istarts_with`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |

```c
bool ic_istarts_with ( const char * s , const char * prefix )
```

Convenience: does a string `s` starts with a given `prefix` ignoring (ascii) case?

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_istarts_with(s := input_s; prefix := input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:458](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L458) · [isocline.h:459](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L459)


<a id="method-capi_5e2f6139bac65a1b"></a>
## `ic_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sz` | `size_t` | Parameter of the source C declaration. |

```c
void * ic_malloc ( size_t sz )
```

Allocate using the current memory allocator.

**Native result:** `void *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_malloc(sz := input_sz)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:615](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L615) · [isocline.h:616](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L616)


<a id="method-capi_6ec3857fc0d04bd9"></a>
## `ic_match_any_token`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |
| `is_token_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |
| `tokens` | `const char * *` | Parameter of the source C declaration. |

```c
long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )
```

Convenience: Do any of the specified tokens match? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0. while `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` returns 4.

Convenience: Do any of the specified tokens match?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
Ensures not to match prefixes or suffixes.
E.g. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` returns 0.

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_match_any_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; tokens := input_tokens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:1041](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1041) · [isocline.h:502](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L502) · [isocline.h:506](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L506)


<a id="method-capi_d6fdec3a5dc59fb4"></a>
## `ic_match_token`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |
| `is_token_char` | `ic_is_char_class_fun_t *` | Parameter of the source C declaration. |
| `token` | `const char *` | Parameter of the source C declaration. |

```c
long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )
```

Convenience: Does this match the specified token? Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes). E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0. while `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` returns 3.

Convenience: Does this match the specified token?
Ensures not to match prefixes or suffixes, and returns the length of the match (in bytes).
E.g. `ic_match_token("function",0,&ic_char_is_letter,"fun")` returns 0.

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_match_token(s := input_s; pos := input_pos; is_token_char := input_is_token_char; token := input_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:1027](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L1027) · [isocline.h:495](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L495) · [isocline.h:499](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L499)


<a id="method-capi_9281e5076b28b044"></a>
## `ic_next_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |

```c
long ic_next_char ( const char * s , long pos )
```

Convenience: return the position of the next code point in a UTF-8 string `s` from postion `pos`. Returns `-1` if `pos < 0` or `pos >= strlen(s)` (or other errors).

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_next_char(s := input_s; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:451](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L451) · [isocline.h:453](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L453)


<a id="method-capi_7bf81d9788fd6f6e"></a>
## `ic_prev_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `pos` | `long` | Parameter of the source C declaration. |

```c
long ic_prev_char ( const char * s , long pos )
```

------------------------------------------------------------- String helpers -------------------------------------------------------------

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_prev_char(s := input_s; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stringbuf.c:914](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/stringbuf.c#L914) · [isocline.h:449](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L449)


<a id="method-capi_9da3a00da448844b"></a>
## `ic_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
void ic_print ( const char * s )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_print(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:92](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e76b63a2d3af3e1"></a>
## `ic_printf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
void ic_printf ( const char * fmt , ... )
```

Print formatted with bbcode markup.

**Native result:** `void`.

see: ic_print()

**Call form:** variadic arguments require a finite typed specialization

Source: [isocline.h:98](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L98) · [isocline.h:100](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L100)


<a id="method-capi_8622c71372dcb45a"></a>
## `ic_println`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
void ic_println ( const char * s )
```

Print with bbcode markup ending with a newline.

**Native result:** `void`.

see: ic_print()

**Call shape:**

```lm2
ui\terminal\isocline\ic_println(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:94](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L94) · [isocline.h:96](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L96)


<a id="method-capi_209ce23533dedb8d"></a>
## `ic_readline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `prompt_text` | `const char *` | The prompt text, can be NULL for the default (""). The displayed prompt becomes `prompt_text` followed by the `prompt_marker` ("> "). |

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

**Call shape:**

```lm2
ui\terminal\isocline\ic_readline(prompt_text := input_prompt_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:51](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L51) · [isocline.h:64](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L64)


<a id="method-capi_3452f8f3be11817e"></a>
## `ic_readline_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `prompt_text` | `const char *` | Parameter of the source C declaration. |
| `completer` | `ic_completer_fun_t *` | Parameter of the source C declaration. |
| `completer_arg` | `void *` | Parameter of the source C declaration. |
| `highlighter` | `ic_highlight_fun_t *` | Parameter of the source C declaration. |
| `highlighter_arg` | `void *` | Parameter of the source C declaration. |

```c
char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )
```

------------------------------------------------------------- Readline with temporary completer and highlighter -------------------------------------------------------------

**Native result:** `char *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_readline_ex(prompt_text := input_prompt_text; completer := input_completer; completer_arg := input_completer_arg; highlighter := input_highlighter; highlighter_arg := input_highlighter_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.c:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L455) · [isocline.h:309](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L309)


<a id="method-capi_3393fa33dc42a126"></a>
## `ic_set_default_completer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `completer` | `ic_completer_fun_t *` | The completion function |
| `arg` | `void *` | Argument passed to the `completer.` There can only be one default completion function, setting it again disables the previous one. The initial completer use `ic_complete_filename`. |

```c
void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )
```

Set the default completion handler.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_default_completer(completer := input_completer; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:167](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L167) · [isocline.h:172](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L172)


<a id="method-capi_8d62eb5031ab95ec"></a>
## `ic_set_default_highlighter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `highlighter` | `ic_highlight_fun_t *` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )
```

Set a syntax highlighter. There can only be one highlight function, setting it again disables the previous one.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_default_highlighter(highlighter := input_highlighter; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:279](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L279) · [isocline.h:281](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L281)


<a id="method-capi_92c9323cfd89adde"></a>
## `ic_set_hint_delay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `delay_ms` | `long` | Parameter of the source C declaration. |

```c
long ic_set_hint_delay ( long delay_ms )
```

Set millisecond delay before a hint is displayed. Can be zero. (500ms by default).

**Native result:** `long`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_hint_delay(delay_ms := input_delay_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:374](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L374) · [isocline.h:375](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L375)


<a id="method-capi_614d49baf463b821"></a>
## `ic_set_history`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fname` | `const char *` | Parameter of the source C declaration. |
| `max_entries` | `long` | Parameter of the source C declaration. |

```c
void ic_set_history ( const char * fname , long max_entries )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_history(fname := input_fname; max_entries := input_max_entries)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:131](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a50a297a2d4013fe"></a>
## `ic_set_insertion_braces`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `brace_pairs` | `const char *` | Parameter of the source C declaration. |

```c
void ic_set_insertion_braces ( const char * brace_pairs )
```

Set matching brace pairs for automatic insertion. Pass `NULL` for the default `()[]{}\"\"''`

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_insertion_braces(brace_pairs := input_brace_pairs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:398](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L398) · [isocline.h:400](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L400)


<a id="method-capi_80a212c5dc28c113"></a>
## `ic_set_matching_braces`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `brace_pairs` | `const char *` | Parameter of the source C declaration. |

```c
void ic_set_matching_braces ( const char * brace_pairs )
```

Set matching brace pairs. Pass `NULL` for the default `"()[]{}"`.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_matching_braces(brace_pairs := input_brace_pairs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:391](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L391) · [isocline.h:393](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L393)


<a id="method-capi_d8d999215646486a"></a>
## `ic_set_prompt_marker`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `prompt_marker` | `const char *` | Parameter of the source C declaration. |
| `continuation_prompt_marker` | `const char *` | Parameter of the source C declaration. |

```c
void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_prompt_marker(prompt_marker := input_prompt_marker; continuation_prompt_marker := input_continuation_prompt_marker)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:325](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c5fcf7acf42bfcd"></a>
## `ic_set_tty_esc_delay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `initial_delay_ms` | `long` | Parameter of the source C declaration. |
| `followup_delay_ms` | `long` | Parameter of the source C declaration. |

```c
void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )
```

Set millisecond delay for reading escape sequences in order to distinguish a lone ESC from the start of a escape sequence. The defaults are 100ms and 10ms, but it may be increased if working with very slow terminals.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_set_tty_esc_delay(initial_delay_ms := input_initial_delay_ms; followup_delay_ms := input_followup_delay_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:383](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L383) · [isocline.h:386](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L386)


<a id="method-capi_687d1351069a49c0"></a>
## `ic_starts_with`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `prefix` | `const char *` | Parameter of the source C declaration. |

```c
bool ic_starts_with ( const char * s , const char * prefix )
```

Convenience: does a string `s` starts with a given `prefix` ?

-------------------------------------------------------------
String matching
-------------------------------------------------------------

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_starts_with(s := input_s; prefix := input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [common.c:76](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/common.c#L76) · [isocline.h:455](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L455) · [isocline.h:456](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L456)


<a id="method-capi_5c9430ea973b3a65"></a>
## `ic_stop_completing`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cenv` | `const ic_completion_env_t *` | Parameter of the source C declaration. |

```c
bool ic_stop_completing ( const ic_completion_env_t * cenv )
```

Do we already have enough completions and should we return if possible? (for improved latency)

**Native result:** `bool`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_stop_completing(cenv := input_cenv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:423](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L423) · [isocline.h:424](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L424)


<a id="method-capi_cbe84f70431e3246"></a>
## `ic_strdup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
const char * ic_strdup ( const char * s )
```

Duplicate a string using the current memory allocator.

**Native result:** `const char *`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_strdup(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:618](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L618) · [isocline.h:619](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L619)


<a id="method-capi_38e0ba10921e93bd"></a>
## `ic_style_close`

### Arguments

No arguments.

```c
void ic_style_close ( void )
```

End a global style.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_style_close()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:116](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L116) · [isocline.h:117](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L117)


<a id="method-capi_5f3f2441b053e3a5"></a>
## `ic_style_def`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `style_name` | `const char *` | The name of the style. |
| `fmt` | `const char *` | The `fmt` string is the content of a tag and can contain other styles. This is very useful to theme the output of a program by assigning standard styles like `em` or `warning` etc. |

```c
void ic_style_def ( const char * style_name , const char * fmt )
```

Define or redefine a style.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_style_def(style_name := input_style_name; fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:106](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L106) · [isocline.h:111](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L111)


<a id="method-capi_b111cd99f579832a"></a>
## `ic_style_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |

```c
void ic_style_open ( const char * fmt )
```

Start a global style that is only reset when calling a matching ic_style_close().

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_style_open(fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:113](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L113) · [isocline.h:114](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L114)


<a id="method-capi_28cc46224cff211a"></a>
## `ic_term_bold`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
void ic_term_bold ( bool enable )
```

Set text attribute to bold.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_bold(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:548](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L548) · [isocline.h:549](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L549)


<a id="method-capi_3006fe08e240fc02"></a>
## `ic_term_color_ansi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `foreground` | `bool` | Parameter of the source C declaration. |
| `color` | `int` | Parameter of the source C declaration. |

```c
void ic_term_color_ansi ( bool foreground , int color )
```

Set text attribute to ansi color palette index between 0 and 255 (or 256 for the ANSI "default" color). (auto matched to smaller palette if not supported)

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_color_ansi(foreground := input_foreground; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:560](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L560) · [isocline.h:562](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L562)


<a id="method-capi_e466eb5c034acf7b"></a>
## `ic_term_color_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `foreground` | `bool` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
void ic_term_color_rgb ( bool foreground , uint32_t color )
```

Set text attribute to 24-bit RGB color (between `0x000000` and `0xFFFFFF`). (auto matched to smaller palette if not supported)

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_color_rgb(foreground := input_foreground; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:564](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L564) · [isocline.h:566](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L566)


<a id="method-capi_e446d263db9c2f4d"></a>
## `ic_term_done`

### Arguments

No arguments.

```c
void ic_term_done ( void )
```

Call this when done with the terminal functions.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_done()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:524](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L524) · [isocline.h:525](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L525)


<a id="method-capi_a173d8b3151bc214"></a>
## `ic_term_flush`

### Arguments

No arguments.

```c
void ic_term_flush ( void )
```

Flush the terminal output. (happens automatically on newline characters ('\n') as well).

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_flush()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:527](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L527) · [isocline.h:529](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L529)


<a id="method-capi_fbf6ed1ab4f53088"></a>
## `ic_term_get_color_bits`

### Arguments

No arguments.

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

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_get_color_bits()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:571](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L571) · [isocline.h:580](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L580)


<a id="method-capi_3957c08faa95c2f2"></a>
## `ic_term_init`

### Arguments

No arguments.

```c
void ic_term_init ( void )
```

------------------------------------------------------------- Terminal -------------------------------------------------------------

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.c:355](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/src/isocline.c#L355) · [isocline.h:522](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L522)


<a id="method-capi_29f3f8112c79c04e"></a>
## `ic_term_italic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
void ic_term_italic ( bool enable )
```

Set text attribute to italic.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_italic(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:554](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L554) · [isocline.h:555](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L555)


<a id="method-capi_fd31b148a34a0d13"></a>
## `ic_term_reset`

### Arguments

No arguments.

```c
void ic_term_reset ( void )
```

Reset the text attributes.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_reset()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [isocline.h:568](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L568) · [isocline.h:569](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L569)


<a id="method-capi_e1e6569a5de43718"></a>
## `ic_term_reverse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
void ic_term_reverse ( bool enable )
```

Set text attribute to reverse video.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_reverse(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:557](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L557) · [isocline.h:558](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L558)


<a id="method-capi_9f547aee30db0611"></a>
## `ic_term_style`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `style` | `const char *` | Parameter of the source C declaration. |

```c
void ic_term_style ( const char * style )
```

Set text attributes from a style.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_style(style := input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:545](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L545) · [isocline.h:546](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L546)


<a id="method-capi_726446a333202550"></a>
## `ic_term_underline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `enable` | `bool` | Parameter of the source C declaration. |

```c
void ic_term_underline ( bool enable )
```

Set text attribute to underline.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_underline(enable := input_enable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:551](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L551) · [isocline.h:552](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L552)


<a id="method-capi_642ef950c2bf7970"></a>
## `ic_term_vwritef`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `args` | `va_list` | Parameter of the source C declaration. |

```c
void ic_term_vwritef ( const char * fmt , va_list args )
```

Write a formatted string to the console.

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_vwritef(fmt := input_fmt; args := input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:542](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L542) · [isocline.h:543](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L543)


<a id="method-capi_4b36eaa0e0460bc7"></a>
## `ic_term_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
void ic_term_write ( const char * s )
```

Write a string to the console (and process CSI escape sequences).

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_write(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:531](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L531) · [isocline.h:532](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L532)


<a id="method-capi_e01127a75d27b729"></a>
## `ic_term_writef`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
void ic_term_writef ( const char * fmt , ... )
```

Write a formatted string to the console. (and process CSI escape sequences)

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [isocline.h:538](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L538) · [isocline.h:540](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L540)


<a id="method-capi_1e4f6762a2e26e9d"></a>
## `ic_term_writeln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
void ic_term_writeln ( const char * s )
```

Write a string to the console and end with a newline (and process CSI escape sequences).

**Native result:** `void`.

**Call shape:**

```lm2
ui\terminal\isocline\ic_term_writeln(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:534](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L534) · [isocline.h:536](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L536)


<a id="method-capi_204c76298c197590"></a>
## `ic_vprintf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `args` | `va_list` | Parameter of the source C declaration. |

```c
void ic_vprintf ( const char * fmt , va_list args )
```

Print formatted with bbcode markup.

**Native result:** `void`.

see: ic_print

**Call shape:**

```lm2
ui\terminal\isocline\ic_vprintf(fmt := input_fmt; args := input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [isocline.h:102](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L102) · [isocline.h:104](https://github.com/daanx/isocline/blob/d55a58139badbe83d61c5d89954fa5bddcabe6d7/include/isocline.h#L104)
