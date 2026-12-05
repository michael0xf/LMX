# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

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

- `document\binary\cbor_error_string`
- `document\binary\cbor_parser_init`
- `document\binary\cmp_init`
- `document\binary\cmp_mp_version`
- `document\binary\cmp_strerror`
- `document\binary\cmp_version`
- `document\binary\mpack_assert_fail` — Implement this and define MPACK_CUSTOM_ASSERT to use a custom assertion function.
- `document\binary\mpack_break_hit`
- `document\binary\mpack_break_hit_format`
- `document\binary\mpack_error_to_string` — Converts an MPack error to a string.
- `document\binary\mpack_print_file_callback`
- `document\binary\mpack_print_flush`
- `document\binary\mpack_str_check_no_null`
- `document\binary\mpack_utf8_check`
- `document\binary\mpack_utf8_check_no_null`
- `document\binary\pb_default_field_callback`
- `document\binary\pb_validate_utf8`
- `document\binary\qcbor_err_to_str` — Get string describing an error code.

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

- `document\binary\UsefulOutBuf_Advance` — Advance the amount output assuming it was written by the caller.
- `document\binary\mpack_track_peek_element`
- `document\binary\mpack_tree_context`
- `document\binary\mpack_tree_destroy`
- `document\binary\mpack_tree_error`
- `document\binary\mpack_tree_flag_error` — Places the tree in the given error state, calling the error callback if one is set.
- `document\binary\mpack_tree_init`
- `document\binary\mpack_tree_init_data` — Initializes a tree parser with the given data.
- `document\binary\mpack_tree_init_error` — Initializes an MPack tree directly into an error state.
- `document\binary\mpack_tree_init_file`
- `document\binary\mpack_tree_init_filename` — Initializes a tree to parse the given file.
- `document\binary\mpack_tree_init_pool` — Initializes a tree parser with the given data, using the given node data pool to store the results.
- `document\binary\mpack_tree_init_stdfile` — Initializes a tree to parse the given libc FILE.
- `document\binary\mpack_tree_init_stream` — Initializes a tree parser from an unbounded stream, or a stream of unknown length.
- `document\binary\mpack_tree_parse` — Parses a MessagePack message into a tree of immutable nodes.
- `document\binary\mpack_tree_root`
- `document\binary\mpack_tree_set_context` — Sets the custom pointer to pass to the tree callbacks, such as teardown.
- `document\binary\mpack_tree_set_error_handler` — Sets the error function to call when an error is flagged on the tree.
- `document\binary\mpack_tree_set_limits` — Sets the maximum byte size and maximum number of nodes allowed per message.
- `document\binary\mpack_tree_set_teardown` — Sets the teardown function to call when the tree is destroyed.
- `document\binary\mpack_tree_size`
- `document\binary\mpack_tree_try_parse` — Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.
- `document\binary\pb_field_iter_begin`
- `document\binary\pb_field_iter_begin_const`
- `document\binary\pb_field_iter_begin_extension`
- `document\binary\pb_field_iter_begin_extension_const`
- `document\binary\pb_field_iter_find`
- `document\binary\pb_field_iter_find_extension`
- `document\binary\pb_field_iter_next`

[All operator groups](../operators.en.md)
