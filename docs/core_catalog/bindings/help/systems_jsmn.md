# systems:jsmn — method reference

Pinned source version: `v1.1.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `jsmn_parser *` | Parameter of the source C declaration. |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

Create JSON parser over an array of tokens

**Native result:** `void`.

**Call shape:**

```lm2
document\json\jsmn\jsmn_init(parser := input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `parser` | `jsmn_parser *` | Parameter of the source C declaration. |
| `js` | `const char *` | Parameter of the source C declaration. |
| `len` | `const size_t` | Parameter of the source C declaration. |
| `tokens` | `jsmntok_t *` | Parameter of the source C declaration. |
| `num_tokens` | `const unsigned int` | Parameter of the source C declaration. |

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

**Native result:** `int`.

**Call shape:**

```lm2
document\json\jsmn\jsmn_parse(parser := input_parser; js := input_js; len := input_len; tokens := input_tokens; num_tokens := input_num_tokens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)
