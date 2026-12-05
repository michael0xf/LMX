# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

Group: `document\binary`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_nanopb.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_nanopb.lmx) |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Byte buffers](document-binary--buffers.en.md) | 51 |
| [Types and values](document-binary--values.en.md) | 214 |
| [Decoding and reading — 1](document-binary--read-01.en.md) | 300 |
| [Decoding and reading — 2](document-binary--read-02.en.md) | 113 |
| [Encoding and writing — 1](document-binary--write-01.en.md) | 300 |
| [Encoding and writing — 2](document-binary--write-02.en.md) | 145 |

## Contents

- [Contexts, options and errors](#purpose-configuration)
- [Trees and traversal](#purpose-trees)

<a id="purpose-configuration"></a>
## Contexts, options and errors

- [`document\binary\cbor_error_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L85)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L86)
- [`document\binary\cmp_init`](../../docs/core_catalog/catalog/archives_cmp.lmx#L49)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/catalog/archives_cmp.lmx#L50)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/catalog/archives_cmp.lmx#L150)
- [`document\binary\cmp_version`](../../docs/core_catalog/catalog/archives_cmp.lmx#L151)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/catalog/archives_mpack.lmx#L94) — Implement this and define MPACK_CUSTOM_ASSERT to use a custom assertion function.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/catalog/archives_mpack.lmx#L98)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/catalog/archives_mpack.lmx#L100)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/catalog/archives_mpack.lmx#L115) — Converts an MPack error to a string.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/catalog/archives_mpack.lmx#L306)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/catalog/archives_mpack.lmx#L307)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/catalog/archives_mpack.lmx#L370)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/catalog/archives_mpack.lmx#L453)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/catalog/archives_mpack.lmx#L454)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L236)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L268)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L546) — Get string describing an error code.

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

[Example and result check](../../docs/core_catalog/bindings/archives_cmp.help.lmx)

<a id="purpose-trees"></a>
## Trees and traversal

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L513) — Advance the amount output assuming it was written by the caller.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/catalog/archives_mpack.lmx#L421)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L427)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/catalog/archives_mpack.lmx#L428)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L429)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L431) — Places the tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/catalog/archives_mpack.lmx#L432)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/catalog/archives_mpack.lmx#L433) — Initializes a tree parser with the given data.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/catalog/archives_mpack.lmx#L434) — Initializes an MPack tree directly into an error state.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/catalog/archives_mpack.lmx#L435)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/catalog/archives_mpack.lmx#L436) — Initializes a tree to parse the given file.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L437) — Initializes a tree parser with the given data, using the given node data pool to store the results.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/catalog/archives_mpack.lmx#L438) — Initializes a tree to parse the given libc FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/catalog/archives_mpack.lmx#L439) — Initializes a tree parser from an unbounded stream, or a stream of unknown length.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/catalog/archives_mpack.lmx#L442) — Parses a MessagePack message into a tree of immutable nodes.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/catalog/archives_mpack.lmx#L444)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/catalog/archives_mpack.lmx#L445) — Sets the custom pointer to pass to the tree callbacks, such as teardown.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/catalog/archives_mpack.lmx#L446) — Sets the error function to call when an error is flagged on the tree.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/catalog/archives_mpack.lmx#L447) — Sets the maximum byte size and maximum number of nodes allowed per message.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/catalog/archives_mpack.lmx#L448) — Sets the teardown function to call when the tree is destroyed.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L449)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/catalog/archives_mpack.lmx#L451) — Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L251)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L252)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L253)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L254)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L255)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L256)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/catalog/archives_nanopb.lmx#L257)

[All operator groups](../operators.en.md)
