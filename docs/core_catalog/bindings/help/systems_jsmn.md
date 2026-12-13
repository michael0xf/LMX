# systems:jsmn — method reference

Pinned source version: `v1.1.0`. License: MIT.

<a id="example"></a>
## LMX example · `jsmn_parse`

Initialize the parser with `jsmn_init`. The object `{"a":1}` occupies seven bytes. Reserve three token records to describe its parts.

```lm2
ReadJsonObject:
    @document\json\jsmn\jsmn_parser: parser
    const: @char: json
    @document\json\jsmn\jsmntok_t: tokens
    return: int
    run:
        const: size_t: length := 7
        const: uint: capacity := 3
        return: document\json\jsmn\jsmn_parse(parser json length tokens capacity)
```

Result 3 means the object, key `a` and number 1 all fit. Token offsets refer to the input text, so keep it while reading the values.

[`jsmn_parse`](#method-capi_b68087f984a35ebb)

## Practical examples

- [Continue parsing an incomplete JSON document](#scenario-data_jsmn_incremental)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

Create JSON parser over an array of tokens

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@jsmn_parser` | Incremental JSON tokenizer state. † |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

**Native result:** `void`.

**Call shape [`jsmn_init`](../document.lm2#L66730):**

```lm2
document\json\jsmn\jsmn_init(input_parser)
```

**Implementation in header:** [jsmn.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-456) · [LMX adapter: document.lm2:66725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66725)

Source: [jsmn.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-89) · [LMX adapter: document.lm2:66725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66725) · [jsmn.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-92) · [LMX adapter: document.lm2:66725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66725)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jsmn.h:92 (jsmn: jsmn_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-92) · [LMX adapter: document.lm2:66725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66725)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@jsmn_parser` | Incremental JSON tokenizer state. † |
| `js` | `const: @char` | JSON source bytes whose token boundaries are extracted. † |
| `len` | `const: size_t` | Number of accessible bytes in the JSON source. † |
| `tokens` | `@jsmntok_t` | JSON token describing a value and its position in the input text. † |
| `num_tokens` | `const: uint` | Number of entries in `tokens`. † |

**LMX result type:** `int`.

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

**Native result:** `int`.

**Call shape [`jsmn_parse`](../document.lm2#L66720):**

```lm2
document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
```

**Implementation in header:** [jsmn.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-265) · [LMX adapter: document.lm2:66706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66706)

Source: [jsmn.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-94) · [LMX adapter: document.lm2:66706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66706) · [jsmn.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-99) · [LMX adapter: document.lm2:66706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66706)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [C source: jsmn.h:99 (jsmn: jsmn_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-99) · [LMX adapter: document.lm2:66706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-66706)

<a id="scenario-data_jsmn_incremental"></a>
**Continue parsing an incomplete JSON document**

Give the parser only the first part of a document. It reports incomplete input; preserve its state and call it again with the full string containing the same prefix.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/jsmn.lm2"

JsmnIncremental:
    return: int
    run:
        []char: inputBytes := "{\"ok\":true,\"n\":7}\0"
        const: @char: input := @inputBytes[0]
        document\json\jsmn\jsmn_parser: parser
        @document\json\jsmn\jsmntok_t: tokens := Standard\malloc(8 * sizeof(document\json\jsmn\jsmntok_t))
        Standard\assert(tokens != 0)
        document\json\jsmn_init(@parser)
        Standard\assert(document\json\jsmn_parse(@parser, input, 10, tokens, 8) = JsmnNative\JSMN_ERROR_PART())
        int: count := document\json\jsmn_parse(@parser, input, Standard\strlen(input), tokens, 8)
        Standard\assert(count = 5)
        Standard\free(tokens)
        Standard\assert(count = 5)
        Standard\puts("incomplete -> complete: 5 tokens")
        return: 0
```

The first call returns JSMN_ERROR_PART and the second returns five tokens for the complete object. Tokens refer to slices of the original string, so retain both the input and token buffer while parsing.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=en&ref=main#line-1)
