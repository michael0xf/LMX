# documents:yxml — method reference

Pinned source version: `66507906673b`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_23a6863cfadd7c26"></a>
## `yxml_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |

**LMX result type:** `yxml_ret_t`.

```c
yxml_ret_t yxml_eof ( yxml_t * )
```

May be called after the last character has been given to yxml_parse(). Returns YXML_OK if the XML document is valid, YXML_EEOF otherwise. Using this function isn't really necessary, but can be used to detect documents that don't end correctly. In particular, an error is returned when the XML document did not contain a (complete) root element, or when the document ended while in a comment or processing instruction.

**Native result:** `yxml_ret_t`.

**Call shape [`yxml_eof`](../document.lm2#L68797):**

```lm2
document\markup\yxml\yxml_eof(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-1053)

Source: [yxml.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L137) · [yxml.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143) · [yxml.c:1053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L1053)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_9ebfdf3b6695c6fa"></a>
## `yxml_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |
| `arg2` | `@` | Caller-provided scratch storage for nested element and attribute names. † |
| `arg3` | `size_t` | Length or extent of the data referenced by `stack`. † |

```c
void yxml_init ( yxml_t * , void * , size_t )
```

**Native result:** `void`.

**Call shape [`yxml_init`](../document.lm2#L68783):**

```lm2
document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

Source: [yxml.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131) · [yxml.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L324)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_97192bcdb93d77e2"></a>
## `yxml_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |
| `arg2` | `int` | Next input byte supplied to the streaming XML parser. † |

**LMX result type:** `yxml_ret_t`.

```c
yxml_ret_t yxml_parse ( yxml_t * , int )
```

**Native result:** `yxml_ret_t`.

**Call shape [`yxml_parse`](../document.lm2#L68770):**

```lm2
document\markup\yxml\yxml_parse(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

Source: [yxml.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134) · [yxml.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.c#L335)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)


<a id="method-capi_0a12629201f8dfec"></a>
## `yxml_symlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |
| `s` | `const_char_ptr` | Name string stored in the parser's stack whose length is requested. † |

**LMX result type:** `size_t`.

```c
static inline size_t yxml_symlen ( yxml_t * x , const char * s )
```

Returns the length of the element name (x->elem), attribute name (x->attr), or PI name (x->pi). This function should ONLY be used directly after the YXML_ELEMSTART, YXML_ATTRSTART or YXML_PISTART (respectively) tokens have been returned by yxml_parse(), calling this at any other time may not give the correct results. This function should also NOT be used on strings other than x->elem, x->attr or x->pi.

**Native result:** `size_t`.

**Call shape [`yxml_symlen`](../document.lm2#L68758):**

```lm2
document\markup\yxml\yxml_symlen(input_x input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156)

Source: [yxml.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L150) · [yxml.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)
