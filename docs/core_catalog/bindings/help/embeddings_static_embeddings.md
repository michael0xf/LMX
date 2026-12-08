# embeddings:static_embeddings — method reference

Pinned source version: `1.0.0-lmx`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `lmx_embedding_status` | Embedding operation status translated to a diagnostic string. † |

**LMX result type:** `const_char_ptr`.

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Native result:** `const char *`.

**Call shape [`lmx_embedding_status_string`](../ml.lm2#L237):**

```lm2
ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_static_embeddings.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-64)

Source: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `table` | `@const_lmx_embedding_table` | Read-only row-major embedding values with vocabulary size, vector dimension, and available element count. † |
| `ids` | `const_uint32_t_ptr` | Already tokenized row IDs whose embedding vectors are averaged; repeated IDs contribute repeatedly. † |
| `token_count` | `size_t` | Number of row IDs to average; zero produces a zero vector. † |
| `normalize` | `int` | Zero keeps the mean as-is; one applies L2 normalization, preserving a zero mean as zero. † |
| `output` | `@float` | Storage for the result produced by the operation. † |
| `output_count` | `size_t` | Number of entries in `output`. † |

**LMX result type:** `lmx_embedding_status`.

```c
lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )
```

Arithmetic mean of the rows selected by ids, optionally L2-normalized.

IDs are already tokenized and filtered by the caller. Repeated IDs count
repeatedly. No unknown/special/pad token is treated specially here.
normalize must be 0 or 1. An empty sequence returns a zero vector and OK;
ids may be NULL only when token_count is zero. A zero mean stays zero.
output_count must be at least table->dimensions; extra elements untouched.

The output must not overlap the table, table->values or ids. All buffers
must actually contain the declared number of elements. The table is read
only; no global state, allocation, file access or model download is used.
On a non-OK return, output contents are unspecified and must not be used.
A double accumulator is used for the mean. Results are C floats,
not a promise of bit-identical NumPy/Model2Vec inference.

**Native result:** `lmx_embedding_status`.

**Call shape [`lmx_static_embeddings_encode_ids`](../ml.lm2#L258):**

```lm2
ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_static_embeddings.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-7)

Source: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)
