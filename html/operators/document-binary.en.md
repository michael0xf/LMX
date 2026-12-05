# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L479) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3146) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L9791) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L18650) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L18903)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L18834)
- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L773)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L1057)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L1083)
- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L1062)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L5619) — Implement this and define MPACK_CUSTOM_ASSERT to use a custom assertion function.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L5624)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/document.lm2#L3577)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L5356) — Converts an MPack error to a string.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L4365)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L5689)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L4813)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L4818)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L4823)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L9963)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L10021)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L13982) — Get string describing an error code.

<a id="example-capi_08f8746b69de6589"></a>
### Example: `document\binary\cmp_mp_version`

Read the MessagePack specification version supported by this CMP snapshot.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\binary\cmp\prepared\cmp_mp_version(request := activeRequest)
```

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/archives_cmp.help.lmx#L59)

<a id="purpose-trees"></a>
## Trees and traversal

MPack can parse a message into a tree and expose its root for traversal. The tree owns its state; retain source bytes as required by the chosen loading method.

| Arguments | Meaning and use |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Input/output storage with its length; MPack limits bound message size and node count, while node_pool supplies preallocated nodes. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | I/O, error and teardown callbacks with user context; close_when_done controls closure of the supplied file stream. |

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13128) — Advance the amount output assuming it was written by the caller.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L3536)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6086)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6091)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6096)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4195) — Places the tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L4508)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L4513) — Initializes a tree parser with the given data.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L4200) — Initializes an MPack tree directly into an error state.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L4525)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L4530) — Initializes a tree to parse the given file.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L4609) — Initializes a tree parser with the given data, using the given node data pool to store the results.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4580) — Initializes a tree to parse the given libc FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L4062) — Initializes a tree parser from an unbounded stream, or a stream of unknown length.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6111) — Parses a MessagePack message into a tree of immutable nodes.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6116)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L6137) — Sets the custom pointer to pass to the tree callbacks, such as teardown.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4003) — Sets the error function to call when an error is flagged on the tree.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L4925) — Sets the maximum byte size and maximum number of nodes allowed per message.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4014) — Sets the teardown function to call when the tree is destroyed.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6121)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6126) — Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L9990)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L9995)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L10006)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L10011)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L9927)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L9973)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L9978)

[All operator groups](../operators.en.md)
