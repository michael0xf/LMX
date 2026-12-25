# netsurf_extra:libhubbub — method reference

Pinned source version: `0.3.8`. License: MIT.

<a id="example"></a>
## LMX example · `hubbub_parser_completed`

Feed the HTML parser the UTF-8 fragment `<p>LMX</p>`. After the final chunk, signal completion. The token handler records events and returns `HUBBUB_OK`.

```lm2
FinishParagraph:
    parser :@document.html\libhubbub\hubbub_parser
    return: document.html\libhubbub\hubbub_error
    run:
        return: document.html\libhubbub\hubbub_parser_completed(parser)
```

The function returns 0 and the handler receives one end-of-file token. The document can now be finalized.

[`hubbub_parser_completed`](#method-capi_4cd886a8d69706ad)

## Practical examples

- [Parse an HTML entity across a chunk boundary](#scenario-more_data_hubbub_chunks)

## Function examples

[`hubbub_parser_destroy`](#worked-capi_8d1840bcbefef2a3)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_17cca74c4d6d4e21"></a>
## `hubbub_error_to_string`

Convert a hubbub error value to a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `hubbub_error` | The error code to convert |

**LMX result type:** `const: @char`.

```c
const char * hubbub_error_to_string ( hubbub_error error )
```

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`hubbub_error_to_string`](../document.lm2#L61635):**

```lm2
document.html\libhubbub\hubbub_error_to_string(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Convert a hubbub error code to a string

</details>

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-12) · [errors.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=en#line-34) · [LMX adapter: document.lm2:61628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61628) · [errors.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=en#line-35) · [LMX adapter: document.lm2:61628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61628)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_4cd886a8d69706ad"></a>
## `hubbub_parser_completed`

Inform the parser that the last chunk of data has been parsed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser to inform |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_completed ( hubbub_parser * parser )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_completed`](../document.lm2#L61719):**

```lm2
document.html\libhubbub\hubbub_parser_completed(input_parser)
```

**C implementation:** [parser.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-279)

Source: [parser.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-273) · [parser.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-98) · [LMX adapter: document.lm2:61712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61712) · [parser.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-99) · [LMX adapter: document.lm2:61712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61712)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_86a323297ca71ae4"></a>
## `hubbub_parser_create`

Create a hubbub parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `const: @char` | Source document encoding, or NULL to autodetect |
| `fix_enc` | `native_bool` | Permit fixing up of encoding if it's frequently misused |
| `parser` | `@@hubbub_parser` | Pointer to location to receive parser instance |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_create ( const char * enc , bool fix_enc , hubbub_parser * * parser )
```

**Result:** HUBBUB_OK on success,
HUBBUB_BADPARM on bad parameters,
HUBBUB_NOMEM on memory exhaustion,
HUBBUB_BADENCODING if `enc` is unsupported

**Call shape [`hubbub_parser_create`](../document.lm2#L61652):**

```lm2
document.html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
```

**C implementation:** [parser.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-41)

Source: [parser.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-30) · [parser.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-66) · [LMX adapter: document.lm2:61640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61640) · [parser.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-67) · [LMX adapter: document.lm2:61640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61640)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_8d1840bcbefef2a3"></a>
## `hubbub_parser_destroy`

Destroy a hubbub parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to destroy |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_destroy ( hubbub_parser * parser )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_destroy`](../document.lm2#L61726):**

```lm2
document.html\libhubbub\hubbub_parser_destroy(input_parser)
```

<a id="worked-capi_8d1840bcbefef2a3"></a>
**LMX example · `hubbub_parser_destroy`**

Collect the inputs of `hubbub_parser_destroy` in one method description.

```lm2
ReadHubbubParserDestroy:
    parser :@document.html\libhubbub\hubbub_parser
    return: document.html\libhubbub\hubbub_error
    run:
        return: document.html\libhubbub\hubbub_parser_destroy(parser)
```

Calling `run` yields a `hubbub_error` value that another method of the same input type can receive.

**C implementation:** [parser.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-102)

Source: [parser.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-96) · [parser.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-69) · [LMX adapter: document.lm2:61712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61712) · [parser.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-70) · [LMX adapter: document.lm2:61712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61712)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_08a5921e4bfab31c"></a>
## `hubbub_parser_insert_chunk`

Insert a chunk of data into a hubbub parser input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to use |
| `data` | `const: @uint8_t` | Data to parse (encoded in the input charset) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_insert_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_insert_chunk`](../document.lm2#L61668):**

```lm2
document.html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

This data is encoded in the input charset

Inserts the given data into the input stream ready for parsing but
does not cause any additional processing of the input. This is
useful to allow hubbub callbacks to add computed data to the input.

Insert a chunk of data into a hubbub parser input stream

Inserts the given data into the input stream ready for parsing but
does not cause any additional processing of the input. This is
useful to allow hubbub callbacks to add computed data to the input.

</details>

**C implementation:** [parser.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-218)

Source: [parser.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-206) · [parser.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-82) · [LMX adapter: document.lm2:61657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61657) · [parser.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-96) · [LMX adapter: document.lm2:61657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61657)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_23415260c32947c8"></a>
## `hubbub_parser_parse_chunk`

This data is encoded in the input charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to use |
| `data` | `const: @uint8_t` | Data to parse (encoded in the input charset) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_parse_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_parse_chunk`](../document.lm2#L61677):**

```lm2
document.html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

Pass a chunk of data to a hubbub parser for parsing

</details>

**C implementation:** [parser.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-235)

Source: [parser.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-227) · [parser.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-78) · [LMX adapter: document.lm2:61657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61657) · [parser.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-79) · [LMX adapter: document.lm2:61657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61657)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)

<a id="scenario-more_data_hubbub_chunks"></a>
**Parse an HTML entity across a chunk boundary**

Feed HTML in two chunks, splitting the &amp; entity between them. A token callback collects text and counts start and end tags.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libhubbub.lm2"

HubbubChunks:
    return: int
    run:
        parser :@document.html\libhubbub\hubbub_parser
        options :document.html\libhubbub\hubbub_parser_optparams
        netsurf_extra_libhubbub.Tokens: output
        standard.memset(@output, 0, sizeof(output))
        standard.assert(document.html\hubbub_parser_create("UTF-8", true, @parser) = netsurf_extra_libhubbub.HUBBUB_OK())
        options\token_handler\handler := netsurf_extra_libhubbub.tokenCallback()
        options\token_handler\pw := @output
        standard.assert(document.html\hubbub_parser_setopt(parser, netsurf_extra_libhubbub.HUBBUB_PARSER_TOKEN_HANDLER(), @options) = netsurf_extra_libhubbub.HUBBUB_OK())
        standard.assert(document.html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "<p>A&am"), 7) = netsurf_extra_libhubbub.HUBBUB_OK())
        standard.assert(document.html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "p;B</p>"), 7) = netsurf_extra_libhubbub.HUBBUB_OK())
        standard.assert(document.html\hubbub_parser_completed(parser) = netsurf_extra_libhubbub.HUBBUB_OK())
        standard.assert(output\starts = 1 && output\ends = 1 && standard.strcmp(@(output\text[0]), "A&B") = 0)
        standard.assert(document.html\hubbub_parser_destroy(parser) = netsurf_extra_libhubbub.HUBBUB_OK())
        standard.puts("HTML tokens: 1 start, 1 end, text A&B")
        return: 0
```

After explicitly completing the stream, the result is A&B with one start tag and one end tag. The caller owns the result buffer and separately releases parser state.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e2784a553a9c62f1"></a>
## `hubbub_parser_read_charset`

Read the document charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to query |
| `source` | `@hubbub_charset_source` | Pointer to location to receive charset source |

**LMX result type:** `const: @char`.

```c
const char * hubbub_parser_read_charset ( hubbub_parser * parser , hubbub_charset_source * source )
```

**Result:** Pointer to charset name (constant; do not free), or NULL if unknown

**Call shape [`hubbub_parser_read_charset`](../document.lm2#L61707):**

```lm2
document.html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
```

**C implementation:** [parser.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-305)

Source: [parser.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-298) · [parser.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-101) · [LMX adapter: document.lm2:61698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61698) · [parser.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-102) · [LMX adapter: document.lm2:61698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61698)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)


<a id="method-capi_53e6c2b008cdd53d"></a>
## `hubbub_parser_setopt`

Configure a hubbub parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to configure |
| `type` | `hubbub_parser_opttype` | Option to set |
| `params` | `@hubbub_parser_optparams` | Option-specific parameters |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_setopt ( hubbub_parser * parser , hubbub_parser_opttype type , hubbub_parser_optparams * params )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_setopt`](../document.lm2#L61693):**

```lm2
document.html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
```

**C implementation:** [parser.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-126)

Source: [parser.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-118) · [parser.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-72) · [LMX adapter: document.lm2:61682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61682) · [parser.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=en#line-73) · [LMX adapter: document.lm2:61682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-61682)

[Explore: How markup, document trees and styles create a web page](../../../../html/read.html?doc=html/reading/html-dom.en.md&lang=en)
