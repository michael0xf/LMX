# Embeddings

Embeddings — the LMX Static Embeddings module.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\embedding`.

Rows are selected from a prepared vector table by ID and averaged. The `normalize` option enables L2 normalization of the result. Inputs are already available IDs and a `float` table with equally sized rows.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L209) | Averaging vectors from a table with optional L2 normalization. |

<a id="purpose-utilities"></a>
## Mean vector and operation result

`lmx_static_embeddings_encode_ids` writes the vector to the supplied array. `lmx_embedding_status_string` explains the returned status code.

| Arguments | Meaning and use |
| --- | --- |
| `table` | Table of `vocabulary_size` rows, each containing `dimensions` float values, stored row by row. |
| `ids`, `token_count` | ID array and length. The corresponding rows are selected; repeated IDs count repeatedly. |
| `normalize` | 0 gives the mean vector, 1 its L2 normalization; a zero vector remains zero. |
| `output`, `output_count` | Buffer of at least `dimensions` float elements; capacity is an element count. |
| `status` | Result code to obtain its textual description. |

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L237)

  **Call shape [`lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L237):**

  ```lm2
  ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lmx_static_embeddings.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-64)

  Source: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_2d81a5a9e0f0d3cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L258)

  Arithmetic mean of the rows selected by ids, optionally L2-normalized.

  **Call shape [`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L258):**

  ```lm2
  ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lmx_static_embeddings.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-7)

  Source: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_1366d11eaa6d7b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

<a id="example-capi_1366d11eaa6d7b12"></a>
### Call template: `ml\embedding\lmx_static_embeddings_encode_ids`

Pool IDs [0, 1] from rows [1, 0] and [0, 1] without normalization, yielding [0.5, 0.5].

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ml\embedding\static_embeddings\const_lmx_embedding_table: table
        const_uint32_t_ptr: ids
        size_t: token_count
        int: normalize
        @float: output
        size_t: output_count
        return: ml\embedding\static_embeddings\lmx_embedding_status
        run:
            return: ml\embedding\lmx_static_embeddings_encode_ids(table ids token_count normalize output output_count)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `table` | lmx_embedding_table with values [1, 0, 0, 1], value_count=4, vocabulary_size=2 and dimensions=2. |
| `ids` | Two uint32_t elements [0, 1]. |
| `token_count` | `2` — Number of token IDs. |
| `normalize` | `0` — Keep the arithmetic mean without L2 normalization. |
| `output` | Writable non-overlapping buffer for two native floats. |
| `output_count` | `2` — Output capacity in float elements. |

Conditions of this example:

- All table, ID and output storage remains live until completion; output must not overlap inputs.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read output[0] through an admitted float-buffer observer. | `0.5` |
| Read output[1] through an admitted float-buffer observer. | `0.5` |

[LMX example](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L76) · [LMX test](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L106)

Test execution status: `NOT_RUN`.
