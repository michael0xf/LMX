# netsurf_extra:libhubbub — method reference

Pinned source version: `0.3.8`. License: MIT.

<a id="example"></a>
## LMX example · `hubbub_parser_completed`

Feed the HTML parser the UTF-8 fragment `<p>LMX</p>`. After the final chunk, signal completion. The token handler records events and returns `HUBBUB_OK`.

```lm2
FinishParagraph:
    @document\html\libhubbub\hubbub_parser: parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_completed(parser)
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

**LMX result type:** `const_char_ptr`.

```c
const char * hubbub_error_to_string ( hubbub_error error )
```

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`hubbub_error_to_string`](../document.lm2#L62168):**

```lm2
document\html\libhubbub\hubbub_error_to_string(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Convert a hubbub error code to a string

</details>

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/utils/errors.c#L12) · [errors.h:34](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L34) · [errors.h:35](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_error_to_string](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)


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

**Call shape [`hubbub_parser_completed`](../document.lm2#L62282):**

```lm2
document\html\libhubbub\hubbub_parser_completed(input_parser)
```

**C implementation:** [parser.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-279)

Source: [parser.c:273](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L273) · [parser.h:98](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L98) · [parser.h:99](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_completed](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)


<a id="method-capi_86a323297ca71ae4"></a>
## `hubbub_parser_create`

Create a hubbub parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `enc` | `const_char_ptr` | Source document encoding, or NULL to autodetect |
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

**Call shape [`hubbub_parser_create`](../document.lm2#L62215):**

```lm2
document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
```

**C implementation:** [parser.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-41)

Source: [parser.c:30](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L30) · [parser.h:66](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L66) · [parser.h:67](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_create](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)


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

**Call shape [`hubbub_parser_destroy`](../document.lm2#L62289):**

```lm2
document\html\libhubbub\hubbub_parser_destroy(input_parser)
```

<a id="worked-capi_8d1840bcbefef2a3"></a>
**LMX example · `hubbub_parser_destroy`**

Collect the inputs of `hubbub_parser_destroy` in one method description.

```lm2
ReadHubbubParserDestroy:
    @document\html\libhubbub\hubbub_parser: parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_destroy(parser)
```

Calling `run` yields a `hubbub_error` value that another method of the same input type can receive.

**C implementation:** [parser.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-102)

Source: [parser.c:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L96) · [parser.h:69](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L69) · [parser.h:70](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_destroy](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)


<a id="method-capi_08a5921e4bfab31c"></a>
## `hubbub_parser_insert_chunk`

Insert a chunk of data into a hubbub parser input stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to use |
| `data` | `const_uint8_t_ptr` | Data to parse (encoded in the input charset) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_insert_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_insert_chunk`](../document.lm2#L62231):**

```lm2
document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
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

Source: [parser.c:206](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L206) · [parser.h:82](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L82) · [parser.h:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_insert_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)


<a id="method-capi_23415260c32947c8"></a>
## `hubbub_parser_parse_chunk`

This data is encoded in the input charset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@hubbub_parser` | Parser instance to use |
| `data` | `const_uint8_t_ptr` | Data to parse (encoded in the input charset) |
| `len` | `size_t` | Length, in bytes, of data |

**LMX result type:** `hubbub_error`.

```c
hubbub_error hubbub_parser_parse_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Result:** HUBBUB_OK on success, appropriate error otherwise

**Call shape [`hubbub_parser_parse_chunk`](../document.lm2#L62240):**

```lm2
document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

Pass a chunk of data to a hubbub parser for parsing

</details>

**C implementation:** [parser.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-235)

Source: [parser.c:227](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L227) · [parser.h:78](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L78) · [parser.h:79](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_parse_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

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
        @document\html\libhubbub\hubbub_parser: parser
        document\html\libhubbub\hubbub_parser_optparams: options
        HubbubNative\Tokens: output
        Standard\memset(@output, 0, sizeof(output))
        Standard\assert(document\html\hubbub_parser_create("UTF-8", true, @parser) = HubbubNative\HUBBUB_OK())
        options\token_handler\handler := HubbubNative\tokenCallback()
        options\token_handler\pw := @output
        Standard\assert(document\html\hubbub_parser_setopt(parser, HubbubNative\HUBBUB_PARSER_TOKEN_HANDLER(), @options) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const_uint8_t_ptr) "<p>A&am"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const_uint8_t_ptr) "p;B</p>"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_completed(parser) = HubbubNative\HUBBUB_OK())
        Standard\assert(output\starts = 1 && output\ends = 1 && Standard\strcmp(@output\text[0], "A&B") = 0)
        Standard\assert(document\html\hubbub_parser_destroy(parser) = HubbubNative\HUBBUB_OK())
        Standard\puts("HTML tokens: 1 start, 1 end, text A&B")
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

**LMX result type:** `const_char_ptr`.

```c
const char * hubbub_parser_read_charset ( hubbub_parser * parser , hubbub_charset_source * source )
```

**Result:** Pointer to charset name (constant; do not free), or NULL if unknown

**Call shape [`hubbub_parser_read_charset`](../document.lm2#L62270):**

```lm2
document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
```

**C implementation:** [parser.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-305)

Source: [parser.c:298](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L298) · [parser.h:101](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L101) · [parser.h:102](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_read_charset](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)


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

**Call shape [`hubbub_parser_setopt`](../document.lm2#L62256):**

```lm2
document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
```

**C implementation:** [parser.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=en#line-126)

Source: [parser.c:118](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L118) · [parser.h:72](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L72) · [parser.h:73](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Repository: libhubbub: hubbub_parser_setopt](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)
