# text_paths:utf8 — method reference

Pinned source version: `pre-ai`. License: Unlicense.

<a id="example"></a>
## LMX example · `utf8codepointsize`

Size a UTF-8 string containing one euro sign, Unicode code point `U+20AC`.

```lm2
EuroSignStorage:
    return: size_t
    run:
        text\utf8\utf8_int32_t: codePoint := 0x20AC
        size_t: bytes := text\utf8\utf8codepointsize(codePoint)
        return: bytes + 1
```

The character occupies 3 bytes. A zero-terminated copy needs 4 bytes.

[`utf8codepointsize`](#method-capi_53f1a42c1a9d876a)

## Practical examples

- [Compare and lowercase Unicode text](#scenario-data_utf8_case)
- [Distinguish UTF-8 characters from bytes](#scenario-data_utf8_lengths)
- [Walk a string by code points](#scenario-data_utf8_walk)

## Function examples

[`utf8size`](#worked-capi_c88f69cfeff3c4d1)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e6711380456bad58"></a>
## `utf8casecmp`

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8casecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8casecmp`](../text.lm2#L12058):**

```lm2
text\utf8\utf8casecmp(input_src1 input_src2)
```

**Implementation in header:** [utf8.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-322) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)

Source: [utf8.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-133) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051) · [utf8.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-136) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:136 (utf8: utf8casecmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-136) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)


<a id="method-capi_232a6c001a15f2c5"></a>
## `utf8casestr`

The position of the utf8 string needle in the utf8 string haystack, case insensitive.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `haystack` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `needle` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8casestr ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8casestr`](../text.lm2#L12040):**

```lm2
text\utf8\utf8casestr(input_haystack input_needle)
```

**Implementation in header:** [utf8.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-997) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)

Source: [utf8.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-238) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033) · [utf8.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-241) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:241 (utf8: utf8casestr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-241) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)


<a id="method-capi_2906612735113e7f"></a>
## `utf8cat`

Append the utf8 string src onto the utf8 string dst.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Writable zero-terminated UTF-8 destination string with capacity for the appended bytes. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Zero-terminated UTF-8 source string whose bytes are appended. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8cat`](../text.lm2#L11993):**

```lm2
text\utf8\utf8cat(input_dst input_src)
```

**Implementation in header:** [utf8.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-352) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)

Source: [utf8.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-138) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984) · [utf8.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-140) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:140 (utf8: utf8cat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-140) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)


<a id="method-capi_4a78281581f3d204"></a>
## `utf8catcodepoint`

Write a codepoint to the given string, and return the address to the next place after the written codepoint. Pass how many bytes left in the buffer to n. If there is not enough space for the codepoint, this function returns null.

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

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8catcodepoint`](../text.lm2#L11979):**

```lm2
text\utf8\utf8catcodepoint(input_str input_chr input_n)
```

**Implementation in header:** [utf8.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1265) · [LMX adapter: text.lm2:11967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11967)

Source: [utf8.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-270) · [LMX adapter: text.lm2:11967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11967) · [utf8.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-275) · [LMX adapter: text.lm2:11967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11967)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:275 (utf8: utf8catcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-275) · [LMX adapter: text.lm2:11967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11967)


<a id="method-capi_886733e3c7c58baf"></a>
## `utf8chr`

Find the first match of the utf8 codepoint chr in the utf8 string src.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8chr ( const utf8_int8_t * src , utf8_int32_t chr )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8chr`](../text.lm2#L11930):**

```lm2
text\utf8\utf8chr(input_src input_chr)
```

**Implementation in header:** [utf8.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-371) · [LMX adapter: text.lm2:11922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11922)

Source: [utf8.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-142) · [LMX adapter: text.lm2:11922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11922) · [utf8.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-144) · [LMX adapter: text.lm2:11922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11922)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:144 (utf8: utf8chr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-144) · [LMX adapter: text.lm2:11922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11922)


<a id="method-capi_35d7f1dc07c470be"></a>
## `utf8cmp`

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8cmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8cmp`](../text.lm2#L12065):**

```lm2
text\utf8\utf8cmp(input_src1 input_src2)
```

**Implementation in header:** [utf8.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-412) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)

Source: [utf8.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-146) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051) · [utf8.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-148) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:148 (utf8: utf8cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-148) · [LMX adapter: text.lm2:12051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12051)


<a id="method-capi_39a4a737ac469144"></a>
## `utf8codepoint`

Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the next utf8 codepoint after the current one in str.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Position in a UTF-8 string from which the current code point is decoded before moving to the next or previous one. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Receives the decoded Unicode code point. † |

**LMX result type:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8codepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

**Native result:** `utf8_nonnull utf8_int8_t *`.

**Call shape [`utf8codepoint`](../text.lm2#L11806):**

```lm2
text\utf8\utf8codepoint(input_str input_out_codepoint)
```

**Implementation in header:** [utf8.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1212) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)

Source: [utf8.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-257) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796) · [utf8.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-260) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:260 (utf8: utf8codepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-260) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)

<a id="scenario-data_utf8_walk"></a>
**Walk a string by code points**

A, Greek omega and a smiley use different byte lengths in UTF-8. The decoder returns the next code-point address, so the caller need not compute character widths.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Walk:
    return: int
    run:
        []char: cursorBytes := "AΩ🙂\0"
        @text\utf8\utf8_int8_t: cursor := @cursorBytes[0]
        text\utf8\utf8_int32_t: codepoint := 0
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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.lm3&lang=en&ref=main#line-1)


<a id="method-capi_ccb68f0c180bb2ef"></a>
## `utf8codepointcalcsize`

Calculates the size of the next utf8 codepoint in str.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_size_t`.

```c
utf8_constexpr14 utf8_nonnull size_t utf8codepointcalcsize ( const utf8_int8_t * str )
```

**Native result:** `utf8_nonnull size_t`.

**Call shape [`utf8codepointcalcsize`](../text.lm2#L12132):**

```lm2
text\utf8\utf8codepointcalcsize(input_str)
```

**Implementation in header:** [utf8.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1237) · [LMX adapter: text.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12126)

Source: [utf8.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-263) · [LMX adapter: text.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12126) · [utf8.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-265) · [LMX adapter: text.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12126)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:265 (utf8: utf8codepointcalcsize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-265) · [LMX adapter: text.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12126)


<a id="method-capi_53f1a42c1a9d876a"></a>
## `utf8codepointsize`

Returns the size of the given codepoint in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `size_t`.

```c
utf8_constexpr14 size_t utf8codepointsize ( utf8_int32_t chr )
```

**Native result:** `size_t`.

**Call shape [`utf8codepointsize`](../text.lm2#L12217):**

```lm2
text\utf8\utf8codepointsize(input_chr)
```

**Implementation in header:** [utf8.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1253) · [LMX adapter: text.lm2:12211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12211)

Source: [utf8.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-267) · [LMX adapter: text.lm2:12211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12211) · [utf8.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-268) · [LMX adapter: text.lm2:12211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:268 (utf8: utf8codepointsize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-268) · [LMX adapter: text.lm2:12211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12211)


<a id="method-capi_54e0658770c43c1e"></a>
## `utf8coll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_constexpr14_impl_int`.

```c
utf8_constexpr14_impl int utf8coll ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )
```

**Native result:** `utf8_constexpr14_impl int`.

**Call form `utf8coll`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [utf8.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-429) · [LMX description: text_paths_utf8.lmx:55](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=en#line-55)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:429 (utf8: utf8coll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-429) · [LMX description: text_paths_utf8.lmx:55](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=en#line-55)


<a id="method-capi_fac68830b9d34f04"></a>
## `utf8cpy`

Copy the utf8 string src onto the memory allocated in dst.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `utf8_int8_t_ptr_utf8_restrict` | Destination storage for the operation result. † |
| `src` | `const_utf8_int8_t_ptr_utf8_restrict` | Source data used by the operation. † |

**LMX result type:** `@utf8_nonnull_utf8_weak_utf8_int8_t`.

```c
utf8_nonnull utf8_weak utf8_int8_t * utf8cpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )
```

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8cpy`](../text.lm2#L12000):**

```lm2
text\utf8\utf8cpy(input_dst input_src)
```

**Implementation in header:** [utf8.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-432) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)

Source: [utf8.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-151) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984) · [utf8.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-153) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:153 (utf8: utf8cpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-153) · [LMX adapter: text.lm2:11984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11984)


<a id="method-capi_635fb3bca4c57100"></a>
## `utf8cspn`

Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints not from the utf8 string reject.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `reject` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8cspn ( const utf8_int8_t * src , const utf8_int8_t * reject )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8cspn`](../text.lm2#L12089):**

```lm2
text\utf8\utf8cspn(input_src input_reject)
```

**Implementation in header:** [utf8.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-448) · [LMX adapter: text.lm2:12081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12081)

Source: [utf8.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-155) · [LMX adapter: text.lm2:12081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12081) · [utf8.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-158) · [LMX adapter: text.lm2:12081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12081)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:158 (utf8: utf8cspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-158) · [LMX adapter: text.lm2:12081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12081)


<a id="method-capi_02dc4a6cd8914159"></a>
## `utf8dup`

Duplicate the utf8 string src by getting its size, malloc'ing a new buffer copying over the data, and returning that. Or 0 if malloc failed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup ( const utf8_int8_t * src )
```

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8dup`](../text.lm2#L12100):**

```lm2
text\utf8\utf8dup(input_src)
```

**Implementation in header:** [utf8.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-499) · [LMX adapter: text.lm2:12093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12093)

Source: [utf8.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-160) · [LMX adapter: text.lm2:12093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12093) · [utf8.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-162) · [LMX adapter: text.lm2:12093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12093)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:162 (utf8: utf8dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-162) · [LMX adapter: text.lm2:12093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12093)


<a id="method-capi_bf9266591a899e9c"></a>
## `utf8dup_ex`

Duplicate the utf8 string src by getting its size, calling alloc_func_ptr to copy over data to a new buffer, and returning that. Or 0 if alloc_func_ptr returned null.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `alloc_func_ptr` | `utf8dup_ex_alloc_func_ptr_callback` | Optional allocation callback used to obtain storage for the duplicated UTF-8 string. † |
| `user_data` | `@utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8dup_ex ( const utf8_int8_t * src , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8dup_ex`](../text.lm2#L11947):**

```lm2
text\utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
```

**Implementation in header:** [utf8.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-503) · [LMX adapter: text.lm2:11935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11935)

Source: [utf8.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-301) · [LMX adapter: text.lm2:11935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11935) · [utf8.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-304) · [LMX adapter: text.lm2:11935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11935)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:304 (utf8: utf8dup_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-304) · [LMX adapter: text.lm2:11935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11935)


<a id="method-capi_dc43988428ce0c5f"></a>
## `utf8fry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_constexpr14_impl_utf8_int8_t`.

```c
utf8_constexpr14_impl utf8_int8_t * utf8fry ( const utf8_int8_t * str )
```

**Native result:** `utf8_constexpr14_impl utf8_int8_t *`.

**Call form `utf8fry`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [utf8.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-540) · [LMX description: text_paths_utf8.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=en#line-60)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:540 (utf8: utf8fry)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-540) · [LMX description: text_paths_utf8.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=en#line-60)


<a id="method-capi_6cdf68dd97272057"></a>
## `utf8islower`

Returns 1 if the given character is lowercase, or 0 if it is not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `int`.

```c
utf8_constexpr14 int utf8islower ( utf8_int32_t chr )
```

**Native result:** `int`.

**Call shape [`utf8islower`](../text.lm2#L12201):**

```lm2
text\utf8\utf8islower(input_chr)
```

**Implementation in header:** [utf8.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1309) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)

Source: [utf8.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-277) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195) · [utf8.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-278) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:278 (utf8: utf8islower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-278) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)


<a id="method-capi_b5e22c2dc6c171c2"></a>
## `utf8isupper`

Returns 1 if the given character is uppercase, or 0 if it is not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chr` | `utf8_int32_t` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `int`.

```c
utf8_constexpr14 int utf8isupper ( utf8_int32_t chr )
```

**Native result:** `int`.

**Call shape [`utf8isupper`](../text.lm2#L12207):**

```lm2
text\utf8\utf8isupper(input_chr)
```

**Implementation in header:** [utf8.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1313) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)

Source: [utf8.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-280) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195) · [utf8.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-281) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:281 (utf8: utf8isupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-281) · [LMX adapter: text.lm2:12195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12195)


<a id="method-capi_4fda53d8fdb7c33c"></a>
## `utf8len`

Number of utf8 codepoints in the utf8 string str, excluding the null terminating byte.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8len ( const utf8_int8_t * str )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8len`](../text.lm2#L12142):**

```lm2
text\utf8\utf8len(input_str)
```

**Implementation in header:** [utf8.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-542) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

Source: [utf8.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-164) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136) · [utf8.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-166) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:166 (utf8: utf8len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-166) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

<a id="scenario-data_utf8_lengths"></a>
**Distinguish UTF-8 characters from bytes**

Validate UTF-8 and then measure the string in two ways. Code-point count describes its Unicode contents, while byte count determines the buffer size.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Lengths:
    return: int
    run:
        []char: inputBytes := "Привет, LMX!\0"
        const: @text\utf8\utf8_int8_t: input := @inputBytes[0]
        Standard\assert(text\utf8valid(input) = 0)
        size_t:
            characters := text\utf8len(input)
            bytes := text\utf8size_lazy(input)
        Standard\assert(characters = 12 && bytes = 18)
        Standard\assert(characters = 12 && bytes = 18)
        Standard\puts("code points: 12, bytes: 18")
        return: 0
```

Привет, LMX! contains 12 code points and occupies 18 bytes without the terminating zero. Each code point is a separate visible character in this example.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0e0831e3724ca341"></a>
## `utf8lwr`

Transform the given string into all lowercase codepoints.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Mutable UTF-8 string whose supported letters are converted to lowercase in place. † |

**LMX result type:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8lwr ( utf8_int8_t * utf8_restrict str )
```

**Native result:** `utf8_nonnull utf8_weak void`.

**Call shape [`utf8lwr`](../text.lm2#L12281):**

```lm2
text\utf8\utf8lwr(input_str)
```

**Implementation in header:** [utf8.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1317) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)

Source: [utf8.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-283) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274) · [utf8.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-284) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:284 (utf8: utf8lwr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-284) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)

<a id="scenario-data_utf8_case"></a>
**Compare and lowercase Unicode text**

First compare two Cyrillic strings without regard to case. Make a separate copy before lowercasing, because the original string literal is read-only.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/text.lm2"

Utf8Case:
    return: int
    run:
        []char:
            upperWord := "ПРИВЕТ\0"
            lowerWord := "привет\0"
        @text\utf8\utf8_int8_t: lower := text\utf8dup(@upperWord[0])
        Standard\assert(lower != 0)
        Standard\assert(text\utf8casecmp(@upperWord[0], @lowerWord[0]) = 0)
        text\utf8lwr(lower)
        Standard\assert(text\utf8cmp(lower, @lowerWord[0]) = 0)
        Standard\puts(lower)
        Standard\free(lower)
        return: 0
```

ПРИВЕТ and привет compare equal in this mode. The lowercased copy contains привет and is released after printing.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e81d3fcc84c908a8"></a>
## `utf8lwrcodepoint`

Make a codepoint lower case if possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `utf8_int32_t` | Unicode code point mapped to the corresponding supported lowercase or uppercase form. † |

**LMX result type:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8lwrcodepoint ( utf8_int32_t cp )
```

**Native result:** `utf8_int32_t`.

**Call shape [`utf8lwrcodepoint`](../text.lm2#L12227):**

```lm2
text\utf8\utf8lwrcodepoint(input_cp)
```

**Implementation in header:** [utf8.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1351) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)

Source: [utf8.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-289) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221) · [utf8.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-290) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:290 (utf8: utf8lwrcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-290) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)


<a id="method-capi_972e0758a5a5fff8"></a>
## `utf8makevalid`

Given a null-terminated string, makes the string valid by replacing invalid codepoints with a 1-byte replacement. Returns 0 on success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@utf8_int8_t` | UTF-8 encoded character data. † |
| `replacement` | `const: utf8_int32_t` | One-byte replacement code point used to overwrite invalid UTF-8 input sequences. † |

**LMX result type:** `utf8_nonnull_utf8_weak_int`.

```c
utf8_nonnull utf8_weak int utf8makevalid ( utf8_int8_t * str , const utf8_int32_t replacement )
```

**Native result:** `utf8_nonnull utf8_weak int`.

**Call shape [`utf8makevalid`](../text.lm2#L11962):**

```lm2
text\utf8\utf8makevalid(input_str input_replacement)
```

**Implementation in header:** [utf8.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1146) · [LMX adapter: text.lm2:11952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11952)

Source: [utf8.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-252) · [LMX adapter: text.lm2:11952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11952) · [utf8.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-254) · [LMX adapter: text.lm2:11952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11952)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:254 (utf8: utf8makevalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-254) · [LMX adapter: text.lm2:11952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11952)


<a id="method-capi_d41ec3b26ed672ad"></a>
## `utf8ncasecmp`

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively, case insensitive. Checking at most n bytes of each utf8 string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncasecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8ncasecmp`](../text.lm2#L11843):**

```lm2
text\utf8\utf8ncasecmp(input_src1 input_src2 input_n)
```

**Implementation in header:** [utf8.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-576) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)

Source: [utf8.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-172) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833) · [utf8.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-176) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:176 (utf8: utf8ncasecmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-176) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)


<a id="method-capi_9ffd9125ac9cdca7"></a>
## `utf8ncat`

Append the utf8 string src onto the utf8 string dst, writing at most n+1 bytes. Can produce an invalid utf8 string if n falls partway through a utf8 codepoint.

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

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8ncat`](../text.lm2#L12017):**

```lm2
text\utf8\utf8ncat(input_dst input_src input_n)
```

**Implementation in header:** [utf8.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-650) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)

Source: [utf8.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-178) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005) · [utf8.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-182) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:182 (utf8: utf8ncat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-182) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)


<a id="method-capi_cde14fea8273125d"></a>
## `utf8ncmp`

Return less than 0, 0, greater than 0 if src1 < src2, src1 == src2, src1 > src2 respectively. Checking at most n bytes of each utf8 string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src1` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `src2` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_int`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )
```

**Native result:** `utf8_nonnull utf8_pure int`.

**Call shape [`utf8ncmp`](../text.lm2#L11852):**

```lm2
text\utf8\utf8ncmp(input_src1 input_src2 input_n)
```

**Implementation in header:** [utf8.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-671) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)

Source: [utf8.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-185) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833) · [utf8.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-189) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:189 (utf8: utf8ncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-189) · [LMX adapter: text.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11833)


<a id="method-capi_aec90389b03506c1"></a>
## `utf8ncpy`

Copy the utf8 string src onto the memory allocated in dst. Copies at most n bytes. If n falls partway through a utf8 codepoint, or if dst doesn't have enough room for a null terminator, the final string will be cut short to preserve utf8 validity.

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

**Native result:** `utf8_nonnull utf8_weak utf8_int8_t *`.

**Call shape [`utf8ncpy`](../text.lm2#L12028):**

```lm2
text\utf8\utf8ncpy(input_dst input_src input_n)
```

**Implementation in header:** [utf8.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-688) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)

Source: [utf8.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-191) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005) · [utf8.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-198) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:198 (utf8: utf8ncpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-198) · [LMX adapter: text.lm2:12005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12005)


<a id="method-capi_6b3da43c17b9d43c"></a>
## `utf8ndup`

Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup ( const utf8_int8_t * src , size_t n )
```

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8ndup`](../text.lm2#L11866):**

```lm2
text\utf8\utf8ndup(input_src input_n)
```

<details>
<summary>Details from the library documentation</summary>

Returns a new string if successful, 0 otherwise

</details>

**Implementation in header:** [utf8.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-725) · [LMX adapter: text.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11857)

Source: [utf8.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-201) · [LMX adapter: text.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11857) · [utf8.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-205) · [LMX adapter: text.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11857)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:205 (utf8: utf8ndup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-205) · [LMX adapter: text.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11857)


<a id="method-capi_f049d65b26e393db"></a>
## `utf8ndup_ex`

Similar to utf8dup, except that at most n bytes of src are copied. If src is longer than n, only n bytes are copied and a null byte is added.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |
| `alloc_func_ptr` | `utf8ndup_ex_alloc_func_ptr_callback` | Optional allocation callback used to obtain storage for the duplicated UTF-8 string. † |
| `user_data` | `@utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_weak_utf8_int8_t`.

```c
utf8_weak utf8_int8_t * utf8ndup_ex ( const utf8_int8_t * src , size_t n , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )
```

**Native result:** `utf8_weak utf8_int8_t *`.

**Call shape [`utf8ndup_ex`](../text.lm2#L11917):**

```lm2
text\utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

Returns a new string if successful, 0 otherwise.

</details>

**Implementation in header:** [utf8.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-729) · [LMX adapter: text.lm2:11903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11903)

Source: [utf8.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-309) · [LMX adapter: text.lm2:11903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11903) · [utf8.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-313) · [LMX adapter: text.lm2:11903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11903)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:313 (utf8: utf8ndup_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-313) · [LMX adapter: text.lm2:11903](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11903)


<a id="method-capi_c987edc43b55b993"></a>
## `utf8nlen`

Similar to utf8len, except that only at most n bytes of src are looked.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nlen ( const utf8_int8_t * str , size_t n )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8nlen`](../text.lm2#L11890):**

```lm2
text\utf8\utf8nlen(input_str input_n)
```

**Implementation in header:** [utf8.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-546) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)

Source: [utf8.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-168) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882) · [utf8.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-169) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:169 (utf8: utf8nlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-169) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)


<a id="method-capi_b5f9fa92914e7c0e"></a>
## `utf8nsize_lazy`

Similar to utf8size, except that only at most n bytes of src are looked and the null terminating byte is excluded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nsize_lazy ( const utf8_int8_t * str , size_t n )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8nsize_lazy`](../text.lm2#L11898):**

```lm2
text\utf8\utf8nsize_lazy(input_str input_n)
```

**Implementation in header:** [utf8.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-900) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)

Source: [utf8.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-224) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882) · [utf8.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-227) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:227 (utf8: utf8nsize_lazy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-227) · [LMX adapter: text.lm2:11882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11882)


<a id="method-capi_1b75e8745ea98eec"></a>
## `utf8nvalid`

Similar to utf8valid, except that only at most n bytes of src are looked.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `n` | `size_t` | Maximum number of source bytes examined or copied; this is not a code-point count. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8nvalid ( const utf8_int8_t * str , size_t n )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8nvalid`](../text.lm2#L11878):**

```lm2
text\utf8\utf8nvalid(input_str input_n)
```

**Implementation in header:** [utf8.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1047) · [LMX adapter: text.lm2:11870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11870)

Source: [utf8.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-248) · [LMX adapter: text.lm2:11870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11870) · [utf8.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-250) · [LMX adapter: text.lm2:11870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:250 (utf8: utf8nvalid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-250) · [LMX adapter: text.lm2:11870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11870)


<a id="method-capi_6d5a7259e943a550"></a>
## `utf8pbrk`

Locates the first occurrence in the utf8 string str of any byte in the utf8 string accept, or 0 if no match was found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `accept` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8pbrk ( const utf8_int8_t * str , const utf8_int8_t * accept )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8pbrk`](../text.lm2#L12112):**

```lm2
text\utf8\utf8pbrk(input_str input_accept)
```

**Implementation in header:** [utf8.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-844) · [LMX adapter: text.lm2:12104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12104)

Source: [utf8.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-207) · [LMX adapter: text.lm2:12104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12104) · [utf8.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-210) · [LMX adapter: text.lm2:12104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12104)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:210 (utf8: utf8pbrk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-210) · [LMX adapter: text.lm2:12104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12104)


<a id="method-capi_8fd7400b89d99c6b"></a>
## `utf8rchr`

Find the last match of the utf8 codepoint chr in the utf8 string src.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `chr` | `int` | Unicode code point to encode, locate or inspect. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8rchr ( const utf8_int8_t * src , int chr )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8rchr`](../text.lm2#L11828):**

```lm2
text\utf8\utf8rchr(input_src input_chr)
```

**Implementation in header:** [utf8.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-772) · [LMX adapter: text.lm2:11820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11820)

Source: [utf8.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-212) · [LMX adapter: text.lm2:11820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11820) · [utf8.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-214) · [LMX adapter: text.lm2:11820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11820)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:214 (utf8: utf8rchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-214) · [LMX adapter: text.lm2:11820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11820)


<a id="method-capi_7f0cca0d23648775"></a>
## `utf8rcodepoint`

Sets out_codepoint to the current utf8 codepoint in str, and returns the address of the previous utf8 codepoint before the current one in str.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_utf8_int8_t_ptr_utf8_restrict` | Position in a UTF-8 string from which the current code point is decoded before moving to the next or previous one. † |
| `out_codepoint` | `utf8_int32_t_ptr_utf8_restrict` | Receives the decoded Unicode code point. † |

**LMX result type:** `@utf8_nonnull_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8rcodepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )
```

**Native result:** `utf8_nonnull utf8_int8_t *`.

**Call shape [`utf8rcodepoint`](../text.lm2#L11815):**

```lm2
text\utf8\utf8rcodepoint(input_str input_out_codepoint)
```

**Implementation in header:** [utf8.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1678) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)

Source: [utf8.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-295) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796) · [utf8.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-298) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:298 (utf8: utf8rcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-298) · [LMX adapter: text.lm2:11796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11796)


<a id="method-capi_c88f69cfeff3c4d1"></a>
## `utf8size`

Number of bytes in the utf8 string str, including the null terminating byte.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size ( const utf8_int8_t * str )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8size`](../text.lm2#L12148):**

```lm2
text\utf8\utf8size(input_str)
```

<a id="worked-capi_c88f69cfeff3c4d1"></a>
**LMX example · `utf8size`**

Collect the inputs of `utf8size` in one method description.

```lm2
ReadUtf8size:
    const: @text\utf8\utf8_int8_t: str
    return: text\utf8\utf8_nonnull_utf8_pure_size_t
    run:
        return: text\utf8\utf8size(str)
```

Calling `run` yields a `utf8_nonnull_utf8_pure_size_t` value that another method of the same input type can receive.

**Implementation in header:** [utf8.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-892) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

Source: [utf8.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-216) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136) · [utf8.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-218) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:218 (utf8: utf8size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-218) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)


<a id="method-capi_1cdde520273e7e30"></a>
## `utf8size_lazy`

Similar to utf8size, except that the null terminating byte is excluded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size_lazy ( const utf8_int8_t * str )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8size_lazy`](../text.lm2#L12154):**

```lm2
text\utf8\utf8size_lazy(input_str)
```

**Implementation in header:** [utf8.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-896) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

Source: [utf8.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-220) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136) · [utf8.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-222) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:222 (utf8: utf8size_lazy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-222) · [LMX adapter: text.lm2:12136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12136)


<a id="method-capi_2ac0db37a43cd112"></a>
## `utf8spn`

Number of utf8 codepoints in the utf8 string src that consists entirely of utf8 codepoints from the utf8 string accept.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `accept` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `utf8_nonnull_utf8_pure_size_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8spn ( const utf8_int8_t * src , const utf8_int8_t * accept )
```

**Native result:** `utf8_nonnull utf8_pure size_t`.

**Call shape [`utf8spn`](../text.lm2#L12077):**

```lm2
text\utf8\utf8spn(input_src input_accept)
```

**Implementation in header:** [utf8.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-908) · [LMX adapter: text.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12069)

Source: [utf8.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-229) · [LMX adapter: text.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12069) · [utf8.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-232) · [LMX adapter: text.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12069)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:232 (utf8: utf8spn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-232) · [LMX adapter: text.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12069)


<a id="method-capi_f4cc4fb5c2d48869"></a>
## `utf8str`

The position of the utf8 string needle in the utf8 string haystack.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `haystack` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |
| `needle` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8str ( const utf8_int8_t * haystack , const utf8_int8_t * needle )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8str`](../text.lm2#L12047):**

```lm2
text\utf8\utf8str(input_haystack input_needle)
```

**Implementation in header:** [utf8.h:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-962) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)

Source: [utf8.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-234) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033) · [utf8.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-236) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:236 (utf8: utf8str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-236) · [LMX adapter: text.lm2:12033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12033)


<a id="method-capi_7e21b60a12aeec03"></a>
## `utf8upr`

Transform the given string into all uppercase codepoints.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `utf8_int8_t_ptr_utf8_restrict` | Mutable UTF-8 string whose supported letters are converted to uppercase in place. † |

**LMX result type:** `utf8_nonnull_utf8_weak_void`.

```c
utf8_nonnull utf8_weak void utf8upr ( utf8_int8_t * utf8_restrict str )
```

**Native result:** `utf8_nonnull utf8_weak void`.

**Call shape [`utf8upr`](../text.lm2#L12288):**

```lm2
text\utf8\utf8upr(input_str)
```

**Implementation in header:** [utf8.h:1334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1334) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)

Source: [utf8.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-286) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274) · [utf8.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-287) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:287 (utf8: utf8upr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-287) · [LMX adapter: text.lm2:12274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12274)


<a id="method-capi_6a51423fc7c61027"></a>
## `utf8uprcodepoint`

Make a codepoint upper case if possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `utf8_int32_t` | Unicode code point mapped to the corresponding supported lowercase or uppercase form. † |

**LMX result type:** `utf8_int32_t`.

```c
utf8_constexpr14 utf8_int32_t utf8uprcodepoint ( utf8_int32_t cp )
```

**Native result:** `utf8_int32_t`.

**Call shape [`utf8uprcodepoint`](../text.lm2#L12233):**

```lm2
text\utf8\utf8uprcodepoint(input_cp)
```

**Implementation in header:** [utf8.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1514) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)

Source: [utf8.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-292) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221) · [utf8.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-293) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:293 (utf8: utf8uprcodepoint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-293) · [LMX adapter: text.lm2:12221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12221)


<a id="method-capi_35a450c3f204b811"></a>
## `utf8valid`

Return 0 on success, or the position of the invalid utf8 codepoint on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @utf8_int8_t` | UTF-8 encoded character data. † |

**LMX result type:** `@utf8_nonnull_utf8_pure_utf8_int8_t`.

```c
utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8valid ( const utf8_int8_t * str )
```

**Native result:** `utf8_nonnull utf8_pure utf8_int8_t *`.

**Call shape [`utf8valid`](../text.lm2#L12122):**

```lm2
text\utf8\utf8valid(input_str)
```

**Implementation in header:** [utf8.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-1043) · [LMX adapter: text.lm2:12116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12116)

Source: [utf8.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-243) · [LMX adapter: text.lm2:12116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12116) · [utf8.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-246) · [LMX adapter: text.lm2:12116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12116)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [C source: utf8.h:246 (utf8: utf8valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=en#line-246) · [LMX adapter: text.lm2:12116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-12116)
