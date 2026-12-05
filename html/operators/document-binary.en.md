# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Byte buffers](document-binary--buffers.en.md) | 51 |
| [Types and values](document-binary--values.en.md) | 214 |
| [Decoding and reading — 1](document-binary--read-01.en.md) | 302 |
| [Decoding and reading — 2](document-binary--read-02.en.md) | 113 |
| [Encoding and writing — 1](document-binary--write-01.en.md) | 298 |
| [Encoding and writing — 2](document-binary--write-02.en.md) | 145 |

## Contents

- [Contexts, options and errors](#purpose-configuration)
- [Trees and traversal](#purpose-trees)

<a id="purpose-configuration"></a>
## Contexts, options and errors

A context connects a format to byte input, output storage and error handling. CMP and MPack use MessagePack, QCBOR and TinyCBOR use CBOR, and Nanopb uses Protocol Buffers.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data`, `buffer`, `buf`, `size` | Input/output storage with its length; MPack limits bound message size and node count, while node_pool supplies preallocated nodes. |
| `error`, `read`, `write`, `skip`, `context` | I/O, error and teardown callbacks with user context; close_when_done controls closure of the supplied file stream. |
| `str`, `bytes`, `message`, `format`, `varargs`, `print`, `istream`, `ostream` | Message text/bytes, a diagnostic-output format or a Nanopb stream/field description. Flags selects operation mode; uErr is a QCBOR error code to store. |

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1150)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3#L1162)
- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1539)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/archives_cmp.lm3#L1555)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2818)
- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/archives_cmp.lm3#L2830)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3609) — Implement this and define MPACK_CUSTOM_ASSERT to use a custom assertion function.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3621)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3633)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/archives_mpack.lm3#L3803) — Converts an MPack error to a string.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6208)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6222)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/archives_mpack.lm3#L6958)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7961)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7974)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L508)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L855)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9968) — Get string describing an error code.

<a id="example-capi_08f8746b69de6589"></a>
### Example: `document\binary\cmp_mp_version`

Read the MessagePack specification version supported by this CMP snapshot.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_cmp\capi_08f8746b69de6589(request := activeRequest)
```

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L58)

<a id="purpose-trees"></a>
## Trees and traversal

MPack can parse a message into a tree and expose its root for traversal. The tree owns its state; retain source bytes as required by the chosen loading method.

| Arguments | Meaning and use |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Input/output storage with its length; MPack limits bound message size and node count, while node_pool supplies preallocated nodes. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | I/O, error and teardown callbacks with user context; close_when_done controls closure of the supplied file stream. |

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3#L9549) — Advance the amount output assuming it was written by the caller.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7579)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7659)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7671)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7683)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7695) — Places the tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7708)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7722) — Initializes a tree parser with the given data.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7736) — Initializes an MPack tree directly into an error state.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7749)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7763) — Initializes a tree to parse the given file.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7777) — Initializes a tree parser with the given data, using the given node data pool to store the results.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7793) — Initializes a tree to parse the given libc FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7808) — Initializes a tree parser from an unbounded stream, or a stream of unknown length.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7848) — Parses a MessagePack message into a tree of immutable nodes.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7860)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7872) — Sets the custom pointer to pass to the tree callbacks, such as teardown.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7885) — Sets the error function to call when an error is flagged on the tree.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7898) — Sets the maximum byte size and maximum number of nodes allowed per message.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7912) — Sets the teardown function to call when the tree is destroyed.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7925)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/archives_mpack.lm3#L7937) — Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L671)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L685)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L699)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L712)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L725)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L738)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/archives_nanopb.lm3#L750)

[All operator groups](../operators.en.md)
