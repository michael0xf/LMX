# Embeddings

Embeddings — the LMX Static Embeddings module.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\embedding`.

Rows are selected from a prepared vector table by ID and averaged. The `normalize` option enables L2 normalization of the result. Inputs are already available IDs and a `float` table with equally sized rows.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) · [Example](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L209) | Averaging vectors from a table with optional L2 normalization. |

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

  <a id="worked-capi_2d81a5a9e0f0d3cc"></a>
  **LMX example · `lmx_embedding_status_string`**

  Save the address returned by `lmx_embedding_status_string` and check it before accessing the data.

  ```lm2
  const_char_ptr: address ml\embedding\static_embeddings\lmx_embedding_status_string(status)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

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

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [lmx_static_embeddings.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-7)

  Source: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_1366d11eaa6d7b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

<a id="example-capi_1366d11eaa6d7b12"></a>
### LMX example · `lmx_static_embeddings_encode_ids`

Store vectors (1, 0) and (0, 1) in two table rows. Supply row indices 0 and 1, reserve two output numbers and disable length normalization.

```lm2
MeanVector:
    @ml\embedding\static_embeddings\const_lmx_embedding_table: table
    const_uint32_t_ptr: ids
    @float: output
    return: ml\embedding\static_embeddings\lmx_embedding_status
    run:
        size_t: count 2
        int: normalize 0
        size_t: capacity 2
        return: ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(table ids count normalize output capacity)
```

Status 0 means success. The output contains the component-wise mean, (0.5, 0.5).

[`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_1366d11eaa6d7b12) · [Reference inputs](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L76) · [Call check](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L106)
