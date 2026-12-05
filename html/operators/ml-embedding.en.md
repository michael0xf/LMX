# Embeddings

Embeddings — the LMX Static Embeddings module.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ml\embedding`.

Rows are selected from a prepared vector table by ID and averaged. The `normalize` option enables L2 normalization of the result. Inputs are already available IDs and a `float` table with equally sized rows.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) | [Adapters](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) | Averaging vectors from a table with optional L2 normalization. |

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

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3#L27)
- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3#L39)

<a id="example-capi_1366d11eaa6d7b12"></a>
### Example: `ml\embedding\lmx_static_embeddings_encode_ids`

Pool IDs [0, 1] from rows [1, 0] and [0, 1] without normalization, yielding [0.5, 0.5].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_embeddings_static_embeddings\capi_1366d11eaa6d7b12(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `table` | lmx_embedding_table with values [1, 0, 0, 1], value_count=4, vocabulary_size=2 and dimensions=2. |
| `ids` | Two uint32_t elements [0, 1]. |
| `token_count` | `2` — Number of token IDs. |
| `normalize` | `0` — Keep the arithmetic mean without L2 normalization. |
| `output` | Writable non-overlapping buffer for two native floats. |
| `output_count` | `2` — Output capacity in float elements. |

Conditions of this example:

- Admit the lmx_embedding_status enum through an explicit typed projection; the saved plan exposes NativeValue.
- All table, ID and output storage remains live until completion; output must not overlap inputs.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx#L70) · [LMX test](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx#L102)


[All operator groups](../operators.en.md)
