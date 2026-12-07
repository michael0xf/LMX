# systems:jsmn — method reference

Pinned source version: `v1.1.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@c.jsmn_parser` | — |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

Create JSON parser over an array of tokens

**Native result:** `void`.

**Call shape [`jsmn_init`](../document.lm2#L60162):**

```lm2
document\json\jsmn\jsmn_init(input_parser)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@c.jsmn_parser` | — |
| `js` | `c.lmx_systems_jsmn_readonly_char_ce5e7b48c5` | — |
| `len` | `c.lmx_systems_jsmn_readonly_size_t_eff0fa6a4c` | — |
| `tokens` | `@c.jsmntok_t` | — |
| `num_tokens` | `c.lmx_systems_jsmn_readonly_unsigned_int_9fd80b1acd` | — |

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

**Native result:** `int`.

**Call shape [`jsmn_parse`](../document.lm2#L60152):**

```lm2
document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)
