# Embeddings

Embeddings — the LMX Static Embeddings module.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml.embedding`.

Rows are selected from a prepared vector table by ID and averaged. The `normalize` option enables L2 normalization of the result. Inputs are already available IDs and a `float` table with equally sized rows.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) · [Example](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L211) | Averaging vectors from a table with optional L2 normalization. |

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

- [`ml.embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L220)

  **Call shape [`lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L220):**

  ```lm2
  ml.embedding\static_embeddings\lmx_embedding_status_string(input_status)
  ```

  <a id="worked-capi_2d81a5a9e0f0d3cc"></a>
  **LMX example · `lmx_embedding_status_string`**

  Save the address returned by `lmx_embedding_status_string` and check it before accessing the data.

  ```lm2
  const: address :@char ml.embedding\static_embeddings\lmx_embedding_status_string(status)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [lmx_static_embeddings.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-64)

  Source: [lmx_static_embeddings.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-47) · [LMX adapter: ml.lm2:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-215)

  [Full method reference](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_2d81a5a9e0f0d3cc).

  <a id="reading-method-capi_2d81a5a9e0f0d3cc"></a>

  [Explore: How vector representations help find similar words and objects](../read.html?doc=html/reading/embeddings.en.md&lang=en)

- [`ml.embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L243)

  Arithmetic mean of the rows selected by ids, optionally L2-normalized.

  **Call shape [`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L243):**

  ```lm2
  ml.embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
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

  Source: [lmx_static_embeddings.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-27) · [LMX adapter: ml.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-225) · [lmx_static_embeddings.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-42) · [LMX adapter: ml.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_1366d11eaa6d7b12).

  <a id="reading-method-capi_1366d11eaa6d7b12"></a>

  [Explore: How vector representations help find similar words and objects](../read.html?doc=html/reading/embeddings.en.md&lang=en)

  <a id="scenario-more_science_mean_token_vector"></a>
  **Mean pooling of token vectors**

  Two tokens have vectors [3,0] and [0,3]. Average their rows from the table, then normalize the result to unit length.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/embeddings_static_embeddings.lm2"

  MeanTokenVector:
      return: int
      run:
          values :[4]float [3, 0, 0, 3]
          ids :[2]uint32_t [0, 1]
          # Vocabulary table with two vectors, each containing two coordinates.
          embeddings_static_embeddings.Table: table
          table\values := @values[0]
          table\value_count := 4
          table\vocabulary_size := 2
          table\dimensions := 2
          out :[2]float
          standard.assert(ml.embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = embeddings_static_embeddings.okay())
          standard.assert(math.fabsf(out[0] - 0.7071067811865475) < 1e-6)
          standard.assert(math.fabsf(out[1] - out[0]) < 1e-6)
          standard.assert(math.fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
          standard.puts("normalized mean = [1/sqrt(2), 1/sqrt(2)]")
          return: 0
  ```

  The mean [1.5,1.5] becomes [1/√2,1/√2]. Check both coordinates and the length; token IDs have already been prepared by the caller.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=en&ref=main#line-1)

<a id="example-capi_1366d11eaa6d7b12"></a>
### LMX example · `lmx_static_embeddings_encode_ids`

Store vectors (1, 0) and (0, 1) in two table rows. Supply row indices 0 and 1, reserve two output numbers and disable length normalization.

```lm2
MeanVector:
    const: table :@ml.embedding\static_embeddings\lmx_embedding_table
    const: ids :@uint32_t
    output :@float
    return: ml.embedding\static_embeddings\lmx_embedding_status
    run:
        count :size_t 2
        normalize :int 0
        capacity :size_t 2
        return: ml.embedding\static_embeddings\lmx_static_embeddings_encode_ids(table ids count normalize output capacity)
```

Status 0 means success. The output contains the component-wise mean, (0.5, 0.5).

[`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#method-capi_1366d11eaa6d7b12) · [Reference inputs](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L76) · [Call check](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L106)

**Practical examples**

- [Mean pooling of token vectors](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.md#scenario-more_science_mean_token_vector)
