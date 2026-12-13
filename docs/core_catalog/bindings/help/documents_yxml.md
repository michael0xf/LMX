# documents:yxml — method reference

Pinned source version: `66507906673b`. License: MIT.

<a id="example"></a>
## LMX example · `yxml_symlen`

Pause XML parsing at the opening event for `<root>`. Pass the parser’s current `elem` pointer as `elementName`.

```lm2
RootNameLength:
    @document\markup\yxml\yxml_t: parser
    const: @char: elementName
    return: size_t
    run:
        return: document\markup\yxml\yxml_symlen(parser elementName)
```

The name `root` occupies 4 bytes. Measure it before advancing the parser to the next event.

[`yxml_symlen`](#method-capi_0a12629201f8dfec)

## Practical examples

- [Read XML events one byte at a time](#scenario-data_yxml_stream)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_23a6863cfadd7c26"></a>
## `yxml_eof`

May be called after the last character has been given to yxml_parse(). Returns YXML_OK if the XML document is valid, YXML_EEOF otherwise. Using this function isn't really necessary, but can be used to detect documents that don't end correctly. In particular, an error is returned when the XML document did not contain a (complete) root element, or when the document ended while in a comment or processing instruction.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |

**LMX result type:** `yxml_ret_t`.

```c
yxml_ret_t yxml_eof ( yxml_t * )
```

**Native result:** `yxml_ret_t`.

**Call shape [`yxml_eof`](../document.lm2#L69626):**

```lm2
document\markup\yxml\yxml_eof(input_arg1)
```

**C implementation:** [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-1053)

Source: [yxml.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-137) · [LMX adapter: document.lm2:69616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69616) · [yxml.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-143) · [LMX adapter: document.lm2:69616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69616) · [yxml.c:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-1053)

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

**Call shape [`yxml_init`](../document.lm2#L69611):**

```lm2
document\markup\yxml\yxml_init(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

Source: [yxml.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-131) · [LMX adapter: document.lm2:69602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69602) · [yxml.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-324)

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

**Call shape [`yxml_parse`](../document.lm2#L69597):**

```lm2
document\markup\yxml\yxml_parse(input_arg1 input_arg2)
```

**C implementation:** [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

Source: [yxml.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-134) · [LMX adapter: document.lm2:69589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69589) · [yxml.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.c&lang=en#line-335)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)

<a id="scenario-data_yxml_stream"></a>
**Read XML events one byte at a time**

Feed XML one byte at a time and count opening and closing events. Check completion after the last byte, then reuse the parser to detect a mismatched closing tag.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/yxml.lm2"

YxmlStream:
    return: int
    run:
        []char: inputBytes := "<shelf><book/><book/></shelf>\0"
        const: @char: input := @inputBytes[0]
        []char: invalidBytes := "<a></b>\0"
        const: @char: invalid := @invalidBytes[0]
        @char: stack := Standard\malloc(512)
        document\markup\yxml\yxml_t: parser
        document\markup\yxml\yxml_ret_t: event
        int:
            starts := 0
            ends := 0
            rejected := 0
        size_t: i := 0
        Standard\assert(stack != 0)
        document\markup\yxml_init(@parser, stack, 512)
        while: input[i] != 0
            event := document\markup\yxml_parse(@parser, input[i])
            Standard\assert(event >= 0)
            if: event = YxmlNative\YXML_ELEMSTART()
                starts := starts + 1
            if: event = YxmlNative\YXML_ELEMEND()
                ends := ends + 1
            i := i + 1
        Standard\assert(document\markup\yxml_eof(@parser) = YxmlNative\YXML_OK())
        Standard\assert(starts = 3 && ends = 3)
        document\markup\yxml_init(@parser, stack, 512)
        i := 0
        while: invalid[i] != 0
            event := document\markup\yxml_parse(@parser, invalid[i])
            if: event < 0
                rejected := 1
                break
            i := i + 1
        Standard\assert(rejected)
        Standard\free(stack)
        Standard\puts("elements: 3, malformed XML rejected")
        return: 0
```

A shelf with two empty book elements produces three starts and three ends. The input `<a></b>` is rejected; release the parser stack after both parses.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_yxml_stream.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0a12629201f8dfec"></a>
## `yxml_symlen`

Returns the length of the element name (x->elem), attribute name (x->attr), or PI name (x->pi). This function should ONLY be used directly after the YXML_ELEMSTART, YXML_ATTRSTART or YXML_PISTART (respectively) tokens have been returned by yxml_parse(), calling this at any other time may not give the correct results. This function should also NOT be used on strings other than x->elem, x->attr or x->pi.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@yxml_t` | Streaming XML parser state containing current element, attribute, text and nesting information. † |
| `s` | `const: @char` | Name string stored in the parser's stack whose length is requested. † |

**LMX result type:** `size_t`.

```c
static inline size_t yxml_symlen ( yxml_t * x , const char * s )
```

**Native result:** `size_t`.

**Call shape [`yxml_symlen`](../document.lm2#L69584):**

```lm2
document\markup\yxml\yxml_symlen(input_x input_s)
```

**Implementation in header:** [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156) · [LMX adapter: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69574)

Source: [yxml.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-150) · [LMX adapter: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69574) · [yxml.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fyxml%2Fyxml.h&lang=en#line-156) · [LMX adapter: document.lm2:69574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69574)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Repository: yxml](https://g.blicky.net/yxml.git/)
