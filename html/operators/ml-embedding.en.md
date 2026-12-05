# Embeddings

[All operator groups](../operators.en.md)

Group: `ml\embedding`.

<a id="library-embeddings-static-embeddings"></a>
## static_embeddings

Pool rows from a caller-owned row-major float table, optionally normalizing the mean; this is neither a tokenizer nor a model downloader.

[Library help](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) · [Operation catalog](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx)

### Example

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
| `table` | lmx\_embedding\_table with values \[1, 0, 0, 1\], value\_count=4, vocabulary\_size=2 and dimensions=2. |
| `ids` | Two uint32\_t elements \[0, 1\]. |
| `token_count` | `2` — Number of token IDs. |
| `normalize` | `0` — Keep the arithmetic mean without L2 normalization. |
| `output` | Writable non-overlapping buffer for two native floats. |
| `output_count` | `2` — Output capacity in float elements. |

Conditions of this example:

- Admit the lmx\_embedding\_status enum through an explicit typed projection; the saved plan exposes NativeValue.
- All table, ID and output storage remains live until completion; output must not overlap inputs.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`ml\embedding\lmx_embedding_status_string`](../../third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47) | `const char * lmx_embedding_status_string ( lmx_embedding_status status )` |
| [`ml\embedding\lmx_static_embeddings_encode_ids`](../../third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42) | `lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )` |

[All operator groups](../operators.en.md)
