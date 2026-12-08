# text_hash_extra:libunibreak — method reference

Pinned source version: `8.0`. License: Zlib AND Unicode-3.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_b48deb2d01ed6ab5"></a>
## `init_graphemebreak`

### Arguments

No arguments.

```c
void init_graphemebreak ( void )
```

Initializes the wordbreak internals. It currently does nothing, but it may in the future.

**Native result:** `void`.

**Call shape [`init_graphemebreak`](../text.lm2#L11245):**

```lm2
text\unicode\libunibreak\init_graphemebreak()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [graphemebreak.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-77)

Source: [graphemebreak.c:73](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L73) · [graphemebreak.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L61)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_d24606064a58768e"></a>
## `init_linebreak`

### Arguments

No arguments.

```c
void init_linebreak ( void )
```

Does nothing. This is kept for binary compatibility.

**Native result:** `void`.

**Call shape [`init_linebreak`](../text.lm2#L11251):**

```lm2
text\unicode\libunibreak\init_linebreak()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [linebreak.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-548)

Source: [linebreak.c:545](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L545) · [linebreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: init_linebreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)


<a id="method-capi_4de5968266451706"></a>
## `init_wordbreak`

### Arguments

No arguments.

```c
void init_wordbreak ( void )
```

Initializes the wordbreak internals. It currently does nothing, but it may in the future.

**Native result:** `void`.

**Call shape [`init_wordbreak`](../text.lm2#L11257):**

```lm2
text\unicode\libunibreak\init_wordbreak()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [wordbreak.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-63)

Source: [wordbreak.c:59](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L59) · [wordbreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: init_wordbreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)


<a id="method-capi_2478e5bc67112c89"></a>
## `is_line_breakable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `char1` | `utf32_t` | the first Unicode character |
| `char2` | `utf32_t` | the second Unicode character |
| `lang` | `const_char_ptr` | language of the input |

**LMX result type:** `int`.

```c
int is_line_breakable ( utf32_t char1 , utf32_t char2 , const char * lang )
```

Tells whether a line break can occur between two Unicode characters. This is a wrapper function to expose a simple interface. Generally speaking, it is better to use #set_linebreaks_utf32 instead, since complicated cases involving combining marks, spaces, etc. cannot be correctly processed.

**Result:** one of #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
#LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR

**Call shape [`is_line_breakable`](../text.lm2#L11236):**

```lm2
text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1656)

Source: [linebreak.c:1643](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1643) · [linebreak.h:76](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: is_line_breakable](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)


<a id="method-capi_bb669dd7d9c42054"></a>
## `set_graphemebreaks_utf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Sets the grapheme breaking information for a UTF-16 input string.

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf16`](../text.lm2#L11088):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [graphemebreak.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-348)

Source: [graphemebreak.c:335](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L335) · [graphemebreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L64)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_984d1a666f433106"></a>
## `set_graphemebreaks_utf32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Sets the grapheme breaking information for a UTF-32 input string.

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf32`](../text.lm2#L11126):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [graphemebreak.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-369)

Source: [graphemebreak.c:356](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L356) · [graphemebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L66)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_b891eef88b9d3255"></a>
## `set_graphemebreaks_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #GRAPHEMEBREAK_BREAK or #GRAPHEMEBREAK_NOBREAK. First element in output array is for the break behind the first character the pointer must point to an array with at least as many elements as there are characters in the string |

```c
void set_graphemebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Sets the grapheme breaking information for a UTF-8 input string.

**Native result:** `void`.

**Call shape [`set_graphemebreaks_utf8`](../text.lm2#L11182):**

```lm2
text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [graphemebreak.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=en#line-327)

Source: [graphemebreak.c:314](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L314) · [graphemebreak.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L62)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Grapheme](https://en.wikipedia.org/wiki/Grapheme) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak](https://github.com/adah1972/libunibreak)


<a id="method-capi_f06785d5966c5853"></a>
## `set_linebreaks_utf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Sets the line breaking information for a UTF-16 input string.

**Native result:** `void`.

see: #set_linebreaks for a note about `lang.`

**Call shape [`set_linebreaks_utf16`](../text.lm2#L11098):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1589)

Source: [linebreak.c:1578](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1578) · [linebreak.h:68](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)


<a id="method-capi_f8eac6bcfe9283d7"></a>
## `set_linebreaks_utf16_per_code_point`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**LMX result type:** `size_t`.

```c
size_t set_linebreaks_utf16_per_code_point ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Sets the line breaking information for a UTF-16 input string.

**Result:** The number of entries in brks filled. This is equal to
the number of code-points in the source string.

see: #set_linebreaks for a note about `lang.`

**Call shape [`set_linebreaks_utf16_per_code_point`](../text.lm2#L11071):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1612)

Source: [linebreak.c:1599](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1599) · [linebreak.h:74](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf16_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)


<a id="method-capi_064a12979df5095d"></a>
## `set_linebreaks_utf32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Sets the line breaking information for a UTF-32 input string.

**Native result:** `void`.

see: #set_linebreaks for a note about `lang.`

**Call shape [`set_linebreaks_utf32`](../text.lm2#L11136):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1633)

Source: [linebreak.c:1622](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1622) · [linebreak.h:70](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)


<a id="method-capi_ca52386c878ed1f0"></a>
## `set_linebreaks_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK, or #LINEBREAK_INSIDEACHAR |

```c
void set_linebreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Sets the line breaking information for a UTF-8 input string.

**Native result:** `void`.

see: #set_linebreaks for a note about `lang.`

**Call shape [`set_linebreaks_utf8`](../text.lm2#L11192):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1545)

Source: [linebreak.c:1534](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1534) · [linebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)


<a id="method-capi_db82fc500e67e2c2"></a>
## `set_linebreaks_utf8_per_code_point`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK, #LINEBREAK_NOBREAK |

**LMX result type:** `size_t`.

```c
size_t set_linebreaks_utf8_per_code_point ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Sets the line breaking information for a UTF-8 input string.

**Result:** The number of entries in brks filled. This is equal to
the number of code-points in the source string.

see: #set_linebreaks for a note about `lang.`

**Call shape [`set_linebreaks_utf8_per_code_point`](../text.lm2#L11165):**

```lm2
text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [linebreak.c:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=en#line-1568)

Source: [linebreak.c:1555](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1555) · [linebreak.h:72](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_linebreaks_utf8_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)


<a id="method-capi_cb2d23e092c29375"></a>
## `set_wordbreaks_utf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf16_t` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf16 ( const utf16_t * s , size_t len , const char * lang , char * brks )
```

Sets the word breaking information for a UTF-16 input string.

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf16`](../text.lm2#L11108):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [wordbreak.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-497)

Source: [wordbreak.c:487](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L487) · [wordbreak.h:67](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)


<a id="method-capi_7f28fbd1caf64b93"></a>
## `set_wordbreaks_utf32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf32_t` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf32 ( const utf32_t * s , size_t len , const char * lang , char * brks )
```

Sets the word breaking information for a UTF-32 input string.

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf32`](../text.lm2#L11146):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [wordbreak.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-517)

Source: [wordbreak.c:507](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L507) · [wordbreak.h:69](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)


<a id="method-capi_970608ec0995ecb6"></a>
## `set_wordbreaks_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@const_utf8_t` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the input |
| `lang` | `const_char_ptr` | [in] language of the input (reserved for future use) |
| `brks` | `@char` | [out] pointer to the output breaking data, containing #WORDBREAK_BREAK, #WORDBREAK_NOBREAK, or #WORDBREAK_INSIDEACHAR |

```c
void set_wordbreaks_utf8 ( const utf8_t * s , size_t len , const char * lang , char * brks )
```

Sets the word breaking information for a UTF-8 input string.

**Native result:** `void`.

**Call shape [`set_wordbreaks_utf8`](../text.lm2#L11202):**

```lm2
text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [wordbreak.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=en#line-477)

Source: [wordbreak.c:467](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L467) · [wordbreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: set_wordbreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)


<a id="method-capi_1e391efbb488d9ac"></a>
## `ub_bsearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `utf32_t` | Unicode code point whose property range is sought. † |
| `ptr` | `const_void_ptr` | Sorted table of property records beginning with inclusive start and end code points. † |
| `count` | `size_t` | Number of range records in the property table. † |
| `size` | `size_t` | Stride in bytes from one property record to the next. † |

**LMX result type:** `const_void_ptr`.

```c
inline const void * ub_bsearch ( utf32_t ch , const void * ptr , size_t count , size_t size )
```

**Native result:** `const void *`.

**Call shape [`ub_bsearch`](../text.lm2#L11218):**

```lm2
text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [unibreakdef.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=en#line-65)

Source: [unibreakdef.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_bsearch](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)


<a id="method-capi_2853df539df9a409"></a>
## `ub_get_next_char_utf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const_void_ptr` | [in] input UTF-16 string |
| `len` | `size_t` | [in] length of the string in words |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf16 ( const void * sv , size_t len , size_t * ip )
```

Gets the next Unicode character in a UTF-16 sequence. The index will be advanced to the next complete character, unless the end of string is reached in the middle of a UTF-16 surrogate pair.

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf16`](../text.lm2#L11034):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unibreakdef.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-119)

Source: [unibreakdef.c:108](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L108) · [unibreakdef.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-16](https://en.wikipedia.org/wiki/UTF-16) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)


<a id="method-capi_72611734c5fad56d"></a>
## `ub_get_next_char_utf32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const_void_ptr` | [in] input UTF-32 string |
| `len` | `size_t` | [in] length of the string in dwords |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf32 ( const void * sv , size_t len , size_t * ip )
```

Gets the next Unicode character in a UTF-32 sequence. The index will be advanced to the next character.

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf32`](../text.lm2#L11043):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unibreakdef.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-161)

Source: [unibreakdef.c:151](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L151) · [unibreakdef.h:63](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)


<a id="method-capi_32e149b3ccd1c48f"></a>
## `ub_get_next_char_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sv` | `const_void_ptr` | [in] input UTF-8 string |
| `len` | `size_t` | [in] length of the string in bytes |
| `ip` | `@size_t` | [in,out] pointer to the index |

**LMX result type:** `utf32_t`.

```c
utf32_t ub_get_next_char_utf8 ( const void * sv , size_t len , size_t * ip )
```

Function Prototype

Gets the next Unicode character in a UTF-8 sequence.  The index will
be advanced to the next complete character, unless the end of string
is reached in the middle of a UTF-8 sequence.

**Result:** the Unicode character beginning at the index; or
#EOS if end of input is encountered

**Call shape [`ub_get_next_char_utf8`](../text.lm2#L11052):**

```lm2
text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unibreakdef.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=en#line-50)

Source: [unibreakdef.c:39](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L39) · [unibreakdef.h:60](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L60) · [unibreakdef.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: UTF-8](https://en.wikipedia.org/wiki/UTF-8) · [Wikipedia: Wrapping (text)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Repository: libunibreak: ub_get_next_char_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)
