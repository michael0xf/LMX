# text_paths:utf8 — method reference

Pinned source version: `pre-ai`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e6711380456bad58"></a>
## `utf8casecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8casecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive.

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8casecmp`](../text.lm2#L12030):**

```lm2
text\utf8\utf8casecmp(input_src1 input_src2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-322)

Source: [utf8.h:133](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L133) · [utf8.h:136](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8casecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L136)


<a id="method-capi_232a6c001a15f2c5"></a>
## `utf8casestr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `haystack` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `needle` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8casestr ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

The position of the utf8 string needle in the utf8 string haystack, case insensitive.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8casestr`](../text.lm2#L12011):**

```lm2
text\utf8\utf8casestr(input_haystack input_needle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-997)

Source: [utf8.h:238](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L238) · [utf8.h:241](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8casestr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L241)


<a id="method-capi_2906612735113e7f"></a>
## `utf8cat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Writable zero-terminated UTF-8 destination string with capacity for the appended bytes. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Zero-terminated UTF-8 source string whose bytes are appended. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

Append the utf8 string src onto the utf8 string dst.

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8cat`](../text.lm2#L11965):**

```lm2
text\utf8\utf8cat(input_dst input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-352)

Source: [utf8.h:138](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L138) · [utf8.h:140](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L140)


<a id="method-capi_4a78281581f3d204"></a>
## `utf8catcodepoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@utf8_int8_t` | UTF-8 encoded character data. † |
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |
| `n` | `size_t` | Number of writable bytes remaining for the encoded code point. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8catcodepoint ( utf8_int8_t * str , utf8_int32_t chr , size_t n )
```

Write a codepoint to the given string, and return the address to the next place after the written codepoint. Pass how many bytes left in the buffer to n. If there is not enough space for the codepoint, this function returns null.

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8catcodepoint`](../text.lm2#L11952):**

```lm2
text\utf8\utf8catcodepoint(input_str input_chr input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1265)

Source: [utf8.h:270](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L270) · [utf8.h:275](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8catcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L275)


<a id="method-capi_886733e3c7c58baf"></a>
## `utf8chr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8chr ( const utf8_int8_t * src , utf8_int32_t chr )
```

Find the first match of the utf8 codepoint chr in the utf8 string src.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8chr`](../text.lm2#L11905):**

```lm2
text\utf8\utf8chr(input_src input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-371)

Source: [utf8.h:142](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L142) · [utf8.h:144](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8chr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L144)


<a id="method-capi_35d7f1dc07c470be"></a>
## `utf8cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8cmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively.

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8cmp`](../text.lm2#L12037):**

```lm2
text\utf8\utf8cmp(input_src1 input_src2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-412)

Source: [utf8.h:146](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L146) · [utf8.h:148](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L148)


<a id="method-capi_39a4a737ac469144"></a>
## `utf8codepoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Position in a UTF-8 string from which the current code point is decoded before moving to the next or previous one. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Receives the decoded Unicode code point. † |

**LMX result type:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8codepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the next utf8 codepoint after the current one in str.

**Native result:** `utf8_nonnull utf8_int8_t *`.

**Call shape [`utf8codepoint`](../text.lm2#L11782):**

```lm2
text\utf8\utf8codepoint(input_str input_out_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1212)

Source: [utf8.h:257](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L257) · [utf8.h:260](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L260)


<a id="method-capi_ccb68f0c180bb2ef"></a>
## `utf8codepointcalcsize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_size_t`.

```c
utf8_constexpr14 utf8_nonnull size_t utf8codepointcalcsize ( const utf8_int8_t * str )
```

Calculates the size of the next utf8 codepoint in str.

**Native result:** `utf8_nonnull size_t`.

**Call shape [`utf8codepointcalcsize`](../text.lm2#L12107):**

```lm2
text\utf8\utf8codepointcalcsize(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1237)

Source: [utf8.h:263](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L263) · [utf8.h:265](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepointcalcsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L265)


<a id="method-capi_53f1a42c1a9d876a"></a>
## `utf8codepointsize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `size_t`.

```c
utf8_constexpr14 size_t utf8codepointsize ( utf8_int32_t chr )
```

Returns the size of the given codepoint in bytes.

**Native result:** `size_t`.

**Call shape [`utf8codepointsize`](../text.lm2#L12186):**

```lm2
text\utf8\utf8codepointsize(input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1253)

Source: [utf8.h:267](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L267) · [utf8.h:268](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8codepointsize](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L268)


<a id="method-capi_54e0658770c43c1e"></a>
## `utf8coll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_constexpr14_impl_int`.

```c
utf8_constexpr14_impl int utf8coll ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Native result:** `utf8_constexpr14_impl int`.

**Call form `utf8coll`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [utf8.h:429](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8coll](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L429)


<a id="method-capi_fac68830b9d34f04"></a>
## `utf8cpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Destination storage for the operation result. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Source data used by the operation. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

Copy the utf8 string src onto the memory allocated in dst.

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8cpy`](../text.lm2#L11972):**

```lm2
text\utf8\utf8cpy(input_dst input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-432)

Source: [utf8.h:151](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L151) · [utf8.h:153](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L153)


<a id="method-capi_635fb3bca4c57100"></a>
## `utf8cspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `reject` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8cspn ( const utf8_int8_t * src , const utf8_int8_t * reject )
```

Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints not from the utf8 string reject.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8cspn`](../text.lm2#L12063):**

```lm2
text\utf8\utf8cspn(input_src input_reject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-448)

Source: [utf8.h:155](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L155) · [utf8.h:158](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8cspn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L158)


<a id="method-capi_02dc4a6cd8914159"></a>
## `utf8dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup ( const utf8_int8_t * src )
```

Duplicate the utf8 string src by getting its size, malloc'ing a new buffer copying over the data, and returning that. Or 0 if malloc failed.

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8dup`](../text.lm2#L12074):**

```lm2
text\utf8\utf8dup(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-499)

Source: [utf8.h:160](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L160) · [utf8.h:162](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8dup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L162)


<a id="method-capi_bf9266591a899e9c"></a>
## `utf8dup_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `alloc_func_ptr` | `utf8dup_ex_alloc_func_ptr_callback` | Optional allocation callback used to obtain storage for the duplicated UTF-8 string. † |
| `user_data` | `@utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup_ex ( const utf8_int8_t * src , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

Duplicate the utf8 string src by getting its size, calling alloc_func_ptr to copy over data to a new buffer, and returning that. Or 0 if alloc_func_ptr returned null.

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8dup_ex`](../text.lm2#L11921):**

```lm2
text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-503)

Source: [utf8.h:301](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L301) · [utf8.h:304](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8dup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L304)


<a id="method-capi_dc43988428ce0c5f"></a>
## `utf8fry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_constexpr14_impl_utf8_int8_t`.

```c
utf8_constexpr14_impl utf8_int8_t * utf8fry ( const utf8_int8_t * str )
```

**Native result:** `utf8_constexpr14_impl utf8_int8_t *`.

**Call form `utf8fry`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [utf8.h:540](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8fry](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L540)


<a id="method-capi_6cdf68dd97272057"></a>
## `utf8islower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `int`.

```c
utf8_constexpr14 int utf8islower ( utf8_int32_t chr )
```

Returns 1 if the given character is lowercase, or 0 if it is not.

**Native result:** `int`.

**Call shape [`utf8islower`](../text.lm2#L12170):**

```lm2
text\utf8\utf8islower(input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1309)

Source: [utf8.h:277](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L277) · [utf8.h:278](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8islower](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L278)


<a id="method-capi_b5e22c2dc6c171c2"></a>
## `utf8isupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `int`.

```c
utf8_constexpr14 int utf8isupper ( utf8_int32_t chr )
```

Returns 1 if the given character is uppercase, or 0 if it is not.

**Native result:** `int`.

**Call shape [`utf8isupper`](../text.lm2#L12176):**

```lm2
text\utf8\utf8isupper(input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1313)

Source: [utf8.h:280](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L280) · [utf8.h:281](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8isupper](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L281)


<a id="method-capi_4fda53d8fdb7c33c"></a>
## `utf8len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8len ( const utf8_int8_t * str )
```

Number of utf8 codepoints in the utf8 string str, excluding the null terminating byte.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8len`](../text.lm2#L12117):**

```lm2
text\utf8\utf8len(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-542)

Source: [utf8.h:164](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L164) · [utf8.h:166](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8len](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L166)


<a id="method-capi_0e0831e3724ca341"></a>
## `utf8lwr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Mutable UTF-8 string whose supported letters are converted to lowercase in place. † |

**LMX result type:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8lwr ( utf8_int8_t * utf8_restrict str )
```

Transform the given string into all lowercase codepoints.

**Native result:** `utf8_nonnull utf8_weak void`.

**Call shape [`utf8lwr`](../text.lm2#L12243):**

```lm2
text\utf8\utf8lwr(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1317)

Source: [utf8.h:283](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L283) · [utf8.h:284](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8lwr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L284)


<a id="method-capi_e81d3fcc84c908a8"></a>
## `utf8lwrcodepoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `utf8_int32_t` | Unicode code point mapped to the corresponding supported lowercase or uppercase form. † |

**LMX result type:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8lwrcodepoint ( utf8_int32_t cp )
```

Make a codepoint lower case if possible.

**Native result:** `utf8_int32_t`.

**Call shape [`utf8lwrcodepoint`](../text.lm2#L12196):**

```lm2
text\utf8\utf8lwrcodepoint(input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1351)

Source: [utf8.h:289](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L289) · [utf8.h:290](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8lwrcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L290)


<a id="method-capi_972e0758a5a5fff8"></a>
## `utf8makevalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@utf8_int8_t` | UTF-8 encoded character data. † |
| `replacement` | `const_utf8_int32_t` | One-byte replacement code point used to overwrite invalid UTF-8 input sequences. † |

**LMX result type:** `utf8_nonnull_utf8_weak_int`.

```c
utf8_nonnull utf8_weak int utf8makevalid ( utf8_int8_t * str , const utf8_int32_t replacement )
```

Given a null-terminated string, makes the string valid by replacing invalid codepoints with a 1-byte replacement. Returns 0 on success.

**Native result:** `utf8_nonnull utf8_weak int`.

**Call shape [`utf8makevalid`](../text.lm2#L11935):**

```lm2
text\utf8\utf8makevalid(input_str input_replacement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1146)

Source: [utf8.h:252](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L252) · [utf8.h:254](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8makevalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L254)


<a id="method-capi_d41ec3b26ed672ad"></a>
## `utf8ncasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncasecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive. Checking at most n bytes of each utf8 string.

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8ncasecmp`](../text.lm2#L11819):**

```lm2
text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-576)

Source: [utf8.h:172](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L172) · [utf8.h:176](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncasecmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L176)


<a id="method-capi_9ffd9125ac9cdca7"></a>
## `utf8ncat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Writable zero-terminated UTF-8 destination string with capacity for the appended bytes. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Zero-terminated UTF-8 source string whose bytes are appended. † |
| `n` | `size_t` | Maximum number of source bytes to append, excluding the added terminating zero. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8ncat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )
```

Append the utf8 string src onto the utf8 string dst, writing at most n+1 bytes. Can produce an invalid utf8 string if n falls partway through a utf8 codepoint.

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8ncat`](../text.lm2#L11988):**

```lm2
text\utf8\utf8ncat(input_dst input_src input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-650)

Source: [utf8.h:178](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L178) · [utf8.h:182](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncat](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L182)


<a id="method-capi_cde14fea8273125d"></a>
## `utf8ncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively. Checking at most n bytes of each utf8 string.

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8ncmp`](../text.lm2#L11828):**

```lm2
text\utf8\utf8ncmp(input_src1 input_src2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-671)

Source: [utf8.h:185](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L185) · [utf8.h:189](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncmp](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L189)


<a id="method-capi_aec90389b03506c1"></a>
## `utf8ncpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Destination storage for the operation result. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Source data used by the operation. † |
| `n` | `size_t` | Destination copy limit in bytes; copying is shortened to preserve a complete UTF-8 sequence and termination. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8ncpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )
```

Copy the utf8 string src onto the memory allocated in dst. Copies at most n bytes. If n falls partway through a utf8 codepoint, or if dst doesn't have enough room for a null terminator, the final string will be cut short to preserve utf8 validity.

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8ncpy`](../text.lm2#L11998):**

```lm2
text\utf8\utf8ncpy(input_dst input_src input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-688)

Source: [utf8.h:191](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L191) · [utf8.h:198](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ncpy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L198)


<a id="method-capi_6b3da43c17b9d43c"></a>
## `utf8ndup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup ( const utf8_int8_t * src , size_t n )
```

Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

Returns a new string if successful, 0 otherwise

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8ndup`](../text.lm2#L11842):**

```lm2
text\utf8\utf8ndup(input_src input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-725)

Source: [utf8.h:201](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L201) · [utf8.h:205](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ndup](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L205)


<a id="method-capi_f049d65b26e393db"></a>
## `utf8ndup_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |
| `alloc_func_ptr` | `utf8ndup_ex_alloc_func_ptr_callback` | Optional allocation callback used to obtain storage for the duplicated UTF-8 string. † |
| `user_data` | `@utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup_ex ( const utf8_int8_t * src , size_t n , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

Returns a new string if successful, 0 otherwise.

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8ndup_ex`](../text.lm2#L11892):**

```lm2
text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-729)

Source: [utf8.h:309](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L309) · [utf8.h:313](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8ndup_ex](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L313)


<a id="method-capi_c987edc43b55b993"></a>
## `utf8nlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nlen ( const utf8_int8_t * str , size_t n )
```

Similar to utf8len, except that only at most n bytes of src are looked.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8nlen`](../text.lm2#L11866):**

```lm2
text\utf8\utf8nlen(input_str input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-546)

Source: [utf8.h:168](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L168) · [utf8.h:169](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nlen](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L169)


<a id="method-capi_b5f9fa92914e7c0e"></a>
## `utf8nsize_lazy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nsize_lazy ( const utf8_int8_t * str , size_t n )
```

Similar to utf8size, except that only at most n bytes of src are looked and the null terminating byte is excluded.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8nsize_lazy`](../text.lm2#L11874):**

```lm2
text\utf8\utf8nsize_lazy(input_str input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-900)

Source: [utf8.h:224](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L224) · [utf8.h:227](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nsize_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L227)


<a id="method-capi_1b75e8745ea98eec"></a>
## `utf8nvalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8nvalid ( const utf8_int8_t * str , size_t n )
```

Similar to utf8valid, except that only at most n bytes of src are looked.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8nvalid`](../text.lm2#L11854):**

```lm2
text\utf8\utf8nvalid(input_str input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1047)

Source: [utf8.h:248](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L248) · [utf8.h:250](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8nvalid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L250)


<a id="method-capi_6d5a7259e943a550"></a>
## `utf8pbrk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `accept` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8pbrk ( const utf8_int8_t * str , const utf8_int8_t * accept )
```

Locates the first occurrence in the utf8 string str of any byte in the utf8 string accept, or 0 if no match was found.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8pbrk`](../text.lm2#L12087):**

```lm2
text\utf8\utf8pbrk(input_str input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-844)

Source: [utf8.h:207](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L207) · [utf8.h:210](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8pbrk](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L210)


<a id="method-capi_8fd7400b89d99c6b"></a>
## `utf8rchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `chr` | `int` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8rchr ( const utf8_int8_t * src , int chr )
```

Find the last match of the utf8 codepoint chr in the utf8 string src.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8rchr`](../text.lm2#L11803):**

```lm2
text\utf8\utf8rchr(input_src input_chr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-772)

Source: [utf8.h:212](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L212) · [utf8.h:214](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8rchr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L214)


<a id="method-capi_7f0cca0d23648775"></a>
## `utf8rcodepoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Position in a UTF-8 string from which the current code point is decoded before moving to the next or previous one. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Receives the decoded Unicode code point. † |

**LMX result type:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8rcodepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the previous utf8 codepoint before the current one in str.

**Native result:** `utf8_nonnull utf8_int8_t *`.

**Call shape [`utf8rcodepoint`](../text.lm2#L11790):**

```lm2
text\utf8\utf8rcodepoint(input_str input_out_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1678)

Source: [utf8.h:295](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L295) · [utf8.h:298](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8rcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L298)


<a id="method-capi_c88f69cfeff3c4d1"></a>
## `utf8size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size ( const utf8_int8_t * str )
```

Number of bytes in the utf8 string str, including the null terminating byte.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8size`](../text.lm2#L12123):**

```lm2
text\utf8\utf8size(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-892)

Source: [utf8.h:216](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L216) · [utf8.h:218](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8size](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L218)


<a id="method-capi_1cdde520273e7e30"></a>
## `utf8size_lazy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size_lazy ( const utf8_int8_t * str )
```

Similar to utf8size, except that the null terminating byte is excluded.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8size_lazy`](../text.lm2#L12129):**

```lm2
text\utf8\utf8size_lazy(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-896)

Source: [utf8.h:220](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L220) · [utf8.h:222](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8size_lazy](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L222)


<a id="method-capi_2ac0db37a43cd112"></a>
## `utf8spn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `accept` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8spn ( const utf8_int8_t * src , const utf8_int8_t * accept )
```

Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints from the utf8 string accept.

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8spn`](../text.lm2#L12050):**

```lm2
text\utf8\utf8spn(input_src input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-908)

Source: [utf8.h:229](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L229) · [utf8.h:232](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8spn](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L232)


<a id="method-capi_f4cc4fb5c2d48869"></a>
## `utf8str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `haystack` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |
| `needle` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8str ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

The position of the utf8 string needle in the utf8 string haystack.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8str`](../text.lm2#L12018):**

```lm2
text\utf8\utf8str(input_haystack input_needle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-962)

Source: [utf8.h:234](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L234) · [utf8.h:236](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8str](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L236)


<a id="method-capi_7e21b60a12aeec03"></a>
## `utf8upr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Mutable UTF-8 string whose supported letters are converted to uppercase in place. † |

**LMX result type:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8upr ( utf8_int8_t * utf8_restrict str )
```

Transform the given string into all uppercase codepoints.

**Native result:** `utf8_nonnull utf8_weak void`.

**Call shape [`utf8upr`](../text.lm2#L12249):**

```lm2
text\utf8\utf8upr(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1334)

Source: [utf8.h:286](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L286) · [utf8.h:287](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8upr](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L287)


<a id="method-capi_6a51423fc7c61027"></a>
## `utf8uprcodepoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `utf8_int32_t` | Unicode code point mapped to the corresponding supported lowercase or uppercase form. † |

**LMX result type:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8uprcodepoint ( utf8_int32_t cp )
```

Make a codepoint upper case if possible.

**Native result:** `utf8_int32_t`.

**Call shape [`utf8uprcodepoint`](../text.lm2#L12202):**

```lm2
text\utf8\utf8uprcodepoint(input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1514)

Source: [utf8.h:292](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L292) · [utf8.h:293](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8uprcodepoint](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L293)


<a id="method-capi_35a450c3f204b811"></a>
## `utf8valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@const_utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8valid ( const utf8_int8_t * str )
```

Return 0 on success, or the position of the invalid utf8 codepoint on failure.

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8valid`](../text.lm2#L12097):**

```lm2
text\utf8\utf8valid(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [utf8.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1043)

Source: [utf8.h:243](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L243) · [utf8.h:246](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Repository: utf8: utf8valid](https://github.com/sheredom/utf8.h/blob/a6cd7d4329e9336518d2e2a449d4f3cb8def54cc/utf8.h#L246)
