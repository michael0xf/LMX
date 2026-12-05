# Embeddings

Embeddings — the LMX Static Embeddings module.

[All operator groups](../operators.en.md)

Group: `ml\embedding`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) | [Adapters](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) | [Catalog](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx) |

<a id="purpose-utilities"></a>
## Parameters and support operations

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx#L41)
- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx#L42)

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

[Example and result check](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx)

[All operator groups](../operators.en.md)
