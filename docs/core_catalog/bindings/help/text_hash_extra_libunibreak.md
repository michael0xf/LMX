# text_hash_extra:libunibreak — method reference

Pinned source version: `8.0`. License: Zlib AND Unicode-3.0.

<a id="example"></a>
## LMX example · `is_line_breakable`

May a line break occur between a and b? Pass Unicode values 97 and 98 with a null language pointer for default rules.

```lm2
BetweenLetters:
    const: @char: language
    return: int
    run:
        text\unicode\libunibreak\utf32_t: left := 97
        text\unicode\libunibreak\utf32_t: right := 98
        return: text\unicode\libunibreak\is_line_breakable(left right language)
```

Code 2 prohibits the break. Ordinary line layout keeps these letters together.

[`is_line_breakable`](#method-capi_2478e5bc67112c89)

## Practical examples

- [Find user-perceived character boundaries](#scenario-more_data_unibreak_graphemes)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_b48deb2d01ed6ab5"></a>
## `init_graphemebreak`

Initializes the wordbreak internals. It currently does nothing, but it may in the future.

### Arguments

No arguments.

```c
void init_graphemebreak ( void )
```

**Native result:** `void`.

**Call shape [`init_graphemebreak`](../text.lm2#L11127):**

```lm2
text\unicode\libunibreak\init_graphemebreak()
```

**C implementation:** [graphemebreak.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-77)

Source: [graphemebreak.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-73) · [graphemebreak.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=en#line-61) · [LMX adapter: text.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_d24606064a58768e"></a>
## `init_linebreak`

Does nothing. This is kept for binary compatibility.

### Arguments

No arguments.

```c
void init_linebreak ( void )
```

**Native result:** `void`.

**Call shape [`init_linebreak`](../text.lm2#L11133):**

```lm2
text\unicode\libunibreak\init_linebreak()
```

**C implementation:** [linebreak.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-548)

Source: [linebreak.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-545) · [linebreak.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-65) · [LMX adapter: text.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:65 (libunibreak: init_linebreak)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-65) · [LMX adapter: text.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11122)


<a id="method-capi_4de5968266451706"></a>
## `init_wordbreak`

Initializes the wordbreak internals. It currently does nothing, but it may in the future.

### Arguments

No arguments.

```c
void init_wordbreak ( void )
```

**Native result:** `void`.

**Call shape [`init_wordbreak`](../text.lm2#L11139):**

```lm2
text\unicode\libunibreak\init_wordbreak()
```

**C implementation:** [wordbreak.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-63)

Source: [wordbreak.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-59) · [wordbreak.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-64) · [LMX adapter: text.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: wordbreak.h:64 (libunibreak: init_wordbreak)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-64) · [LMX adapter: text.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11122)


<a id="method-capi_2478e5bc67112c89"></a>
## `is_line_breakable`

Tells whether a line break can occur between two Unicode characters. This is a wrapper function to expose a simple interface. Generally speaking, it is better to use #set_linebreaks_utf32 instead, since complicated cases involving combining marks, spaces, etc. cannot be correctly processed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `char1` | `utf32_t` | the first Unicode character |
| `char2` | `utf32_t` | the second Unicode character |
| `lang` | `const: @char` | language of the input |

**LMX result type:** `int`.

```c
int is_line_breakable ( utf32_t char1 , utf32_t char2 , const char * lang )
```

**Result:** one of #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
#LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR

**Call shape [`is_line_breakable`](../text.lm2#L11118):**

```lm2
text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
```

**C implementation:** [linebreak.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1656)

Source: [linebreak.c:1643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1643) · [linebreak.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-76) · [LMX adapter: text.lm2:11105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11105)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:76 (libunibreak: is_line_breakable)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-76) · [LMX adapter: text.lm2:11105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11105)


<a id="method-capi_bb669dd7d9c42054"></a>
## `set_graphemebreaks_utf16`

Sets the grapheme breaking information for a UTF-16 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf16`](../text.lm2#L10970):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
```

**C implementation:** [graphemebreak.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-348)

Source: [graphemebreak.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-335) · [graphemebreak.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=en#line-64) · [LMX adapter: text.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_984d1a666f433106"></a>
## `set_graphemebreaks_utf32`

Sets the grapheme breaking information for a UTF-32 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf32`](../text.lm2#L11008):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
```

**C implementation:** [graphemebreak.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-369)

Source: [graphemebreak.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-356) · [graphemebreak.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=en#line-66) · [LMX adapter: text.lm2:10995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10995)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_b891eef88b9d3255"></a>
## `set_graphemebreaks_utf8`

Sets the grapheme breaking information for a UTF-8 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf8`](../text.lm2#L11064):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
```

**C implementation:** [graphemebreak.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-327)

Source: [graphemebreak.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-314) · [graphemebreak.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=en#line-62) · [LMX adapter: text.lm2:11051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11051)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)

<a id="scenario-more_data_unibreak_graphemes"></a>
**Find user-perceived character boundaries**

The letter a followed by a combining accent occupies three UTF-8 bytes but forms one user-perceived character, a grapheme cluster. Append b and locate the cluster boundaries.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/text_hash_extra_libunibreak.lm2"

UnibreakGraphemes:
    return: int
    run:
        [4]uint8_t: characters := ['a', 0xcc, 0x81, 'b']
        [4]char: marks
        text\unicode\init_graphemebreak()
        text\unicode\set_graphemebreaks_utf8(@characters[0], 4, 0, @marks[0])
        Standard\assert(marks[0] = UnibreakNative\GRAPHEMEBREAK_NOBREAK() && marks[1] = UnibreakNative\GRAPHEMEBREAK_INSIDEACHAR())
        Standard\assert(marks[2] = UnibreakNative\GRAPHEMEBREAK_BREAK() && marks[3] = UnibreakNative\GRAPHEMEBREAK_BREAK())
        Standard\puts("4 UTF-8 bytes: 2 grapheme clusters")
        return: 0
```

Boundaries occur after the accent and after b; the accent’s first byte is marked as inside a character. The result has two clusters without separating a letter from its accent.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f06785d5966c5853"></a>
## `set_linebreaks_utf16`

Sets the line breaking information for a UTF-16 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_linebreaks_utf16`](../text.lm2#L10980):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
```

<details>
<summary>Details from the library documentation</summary>

see: #set_linebreaks for a note about `lang.`

</details>

**C implementation:** [linebreak.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1589)

Source: [linebreak.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1578) · [linebreak.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-68) · [LMX adapter: text.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:68 (libunibreak: set_linebreaks_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-68) · [LMX adapter: text.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10957)


<a id="method-capi_f8eac6bcfe9283d7"></a>
## `set_linebreaks_utf16_per_code_point`

Sets the line breaking information for a UTF-16 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**LMX result type:** `size_t`.

```c
size_t set_linebreaks_utf16_per_code_point ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Result:** The number of entries in brks filled. This is equal to
the number of code-points in the source string.

**Call shape [`set_linebreaks_utf16_per_code_point`](../text.lm2#L10953):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
```

<details>
<summary>Details from the library documentation</summary>

see: #set_linebreaks for a note about `lang.`

</details>

**C implementation:** [linebreak.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1612)

Source: [linebreak.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1599) · [linebreak.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-74) · [LMX adapter: text.lm2:10939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10939)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:74 (libunibreak: set_linebreaks_utf16_per_code_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-74) · [LMX adapter: text.lm2:10939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10939)


<a id="method-capi_064a12979df5095d"></a>
## `set_linebreaks_utf32`

Sets the line breaking information for a UTF-32 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_linebreaks_utf32`](../text.lm2#L11018):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
```

<details>
<summary>Details from the library documentation</summary>

see: #set_linebreaks for a note about `lang.`

</details>

**C implementation:** [linebreak.c:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1633)

Source: [linebreak.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1622) · [linebreak.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-70) · [LMX adapter: text.lm2:10995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10995)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:70 (libunibreak: set_linebreaks_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-70) · [LMX adapter: text.lm2:10995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10995)


<a id="method-capi_ca52386c878ed1f0"></a>
## `set_linebreaks_utf8`

Sets the line breaking information for a UTF-8 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_linebreaks_utf8`](../text.lm2#L11074):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
```

<details>
<summary>Details from the library documentation</summary>

see: #set_linebreaks for a note about `lang.`

</details>

**C implementation:** [linebreak.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1545)

Source: [linebreak.c:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1534) · [linebreak.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-66) · [LMX adapter: text.lm2:11051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11051)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:66 (libunibreak: set_linebreaks_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-66) · [LMX adapter: text.lm2:11051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11051)


<a id="method-capi_db82fc500e67e2c2"></a>
## `set_linebreaks_utf8_per_code_point`

Sets the line breaking information for a UTF-8 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**LMX result type:** `size_t`.

```c
size_t set_linebreaks_utf8_per_code_point ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Result:** The number of entries in brks filled. This is equal to
the number of code-points in the source string.

**Call shape [`set_linebreaks_utf8_per_code_point`](../text.lm2#L11047):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
```

<details>
<summary>Details from the library documentation</summary>

see: #set_linebreaks for a note about `lang.`

</details>

**C implementation:** [linebreak.c:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1568)

Source: [linebreak.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1555) · [linebreak.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-72) · [LMX adapter: text.lm2:11033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11033)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: linebreak.h:72 (libunibreak: set_linebreaks_utf8_per_code_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=en#line-72) · [LMX adapter: text.lm2:11033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11033)


<a id="method-capi_cb2d23e092c29375"></a>
## `set_wordbreaks_utf16`

Sets the word breaking information for a UTF-16 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf16`](../text.lm2#L10990):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
```

**C implementation:** [wordbreak.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-497)

Source: [wordbreak.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-487) · [wordbreak.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-67) · [LMX adapter: text.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: wordbreak.h:67 (libunibreak: set_wordbreaks_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-67) · [LMX adapter: text.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10957)


<a id="method-capi_7f28fbd1caf64b93"></a>
## `set_wordbreaks_utf32`

Sets the word breaking information for a UTF-32 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf32`](../text.lm2#L11028):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
```

**C implementation:** [wordbreak.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-517)

Source: [wordbreak.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-507) · [wordbreak.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-69) · [LMX adapter: text.lm2:10995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10995)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: wordbreak.h:69 (libunibreak: set_wordbreaks_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-69) · [LMX adapter: text.lm2:10995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10995)


<a id="method-capi_970608ec0995ecb6"></a>
## `set_wordbreaks_utf8`

Sets the word breaking information for a UTF-8 input string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const: @char` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf8`](../text.lm2#L11084):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
```

**C implementation:** [wordbreak.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-477)

Source: [wordbreak.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-467) · [wordbreak.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-65) · [LMX adapter: text.lm2:11051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11051)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: wordbreak.h:65 (libunibreak: set_wordbreaks_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=en#line-65) · [LMX adapter: text.lm2:11051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11051)


<a id="method-capi_1e391efbb488d9ac"></a>
## `ub_bsearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `utf32_t` | Unicode code point whose property range is sought. † |
| `ptr` | `const: @` | Sorted table of property records beginning with inclusive start and end code points. † |
| `count` | `size_t` | Number of range records in the property table. † |
| `size` | `size_t` | Stride in bytes from one property record to the next. † |

**LMX result type:** `const: @`.

```c
inline const void * ub_bsearch ( utf32_t ch , const void * ptr , size_t count , size_t size )
```

**Native result:** `const void *`.

**Call shape [`ub_bsearch`](../text.lm2#L11100):**

```lm2
text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
```

**Implementation in header:** [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-65) · [LMX adapter: text.lm2:11089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11089)

Source: [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-65) · [LMX adapter: text.lm2:11089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11089)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: unibreakdef.h:65 (libunibreak: ub_bsearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-65) · [LMX adapter: text.lm2:11089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-11089)


<a id="method-capi_2853df539df9a409"></a>
## `ub_get_next_char_utf16`

Gets the next Unicode character in a UTF-16 sequence. The index will be advanced to the next complete character, unless the end of string is reached in the middle of a UTF-16 surrogate pair.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const: @` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the string in words |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf16 ( const void * sv , size_t len , size_t * ip )
```

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf16`](../text.lm2#L10916):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
```

**C implementation:** [unibreakdef.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-119)

Source: [unibreakdef.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-108) · [unibreakdef.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-62) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: unibreakdef.h:62 (libunibreak: ub_get_next_char_utf16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-62) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)


<a id="method-capi_72611734c5fad56d"></a>
## `ub_get_next_char_utf32`

Gets the next Unicode character in a UTF-32 sequence. The index will be advanced to the next character.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const: @` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the string in dwords |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf32 ( const void * sv , size_t len , size_t * ip )
```

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf32`](../text.lm2#L10925):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
```

**C implementation:** [unibreakdef.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-161)

Source: [unibreakdef.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-151) · [unibreakdef.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-63) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: unibreakdef.h:63 (libunibreak: ub_get_next_char_utf32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-63) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)


<a id="method-capi_32e149b3ccd1c48f"></a>
## `ub_get_next_char_utf8`

Function Prototype

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const: @` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the string in bytes |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf8 ( const void * sv , size_t len , size_t * ip )
```

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf8`](../text.lm2#L10934):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
```

<details>
<summary>Details from the library documentation</summary>

Gets the next Unicode character in a UTF-8 sequence.  The index will
be advanced to the next complete character, unless the end of string
is reached in the middle of a UTF-8 sequence.

</details>

**C implementation:** [unibreakdef.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-50)

Source: [unibreakdef.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-39) · [unibreakdef.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-60) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904) · [unibreakdef.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-61) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [C source: unibreakdef.h:61 (libunibreak: ub_get_next_char_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-61) · [LMX adapter: text.lm2:10904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10904)
