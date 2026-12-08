# systems:jsmn — method reference

Pinned source version: `v1.1.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@jsmn_parser` | Incremental JSON tokenizer state. † |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

Create JSON parser over an array of tokens

**Native result:** `void`.

**Call shape [`jsmn_init`](../document.lm2#L66013):**

```lm2
document\json\jsmn\jsmn_init(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jsmn.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-456)

Source: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jsmn: jsmn_init](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@jsmn_parser` | Incremental JSON tokenizer state. † |
| `js` | `const_char_ptr` | JSON source bytes whose token boundaries are extracted. † |
| `len` | `const_size_t` | Number of accessible bytes in the JSON source. † |
| `tokens` | `@jsmntok_t` | JSON token describing a value and its position in the input text. † |
| `num_tokens` | `const_uint` | Number of entries in `tokens`. † |

**LMX result type:** `int`.

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

**Native result:** `int`.

**Call shape [`jsmn_parse`](../document.lm2#L66003):**

```lm2
document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [jsmn.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-265)

Source: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Parsing](https://en.wikipedia.org/wiki/Parsing) · [Wikipedia: JSON](https://en.wikipedia.org/wiki/JSON) · [Repository: jsmn: jsmn_parse](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)
