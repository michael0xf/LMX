# embeddings:static_embeddings — method reference

Pinned source version: `1.0.0-lmx`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `status` | `lmx_embedding_status` | Parameter of the source C declaration. |

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
ml\embedding\static_embeddings\lmx_embedding_status_string(status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `table` | `const lmx_embedding_table *` | Parameter of the source C declaration. |
| `ids` | `const uint32_t *` | Parameter of the source C declaration. |
| `token_count` | `size_t` | Parameter of the source C declaration. |
| `normalize` | `int` | Parameter of the source C declaration. |
| `output` | `float *` | Parameter of the source C declaration. |
| `output_count` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(table := input_table; ids := input_ids; token_count := input_token_count; normalize := input_normalize; output := input_output; output_count := input_output_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)
