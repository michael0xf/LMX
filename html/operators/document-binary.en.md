# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L542) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L3549) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L10994) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L11788) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L20812) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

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

- [`document\binary\cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L22931)
- [`document\binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L22932)
- [`document\binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L22996)
- [`document\binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L22997)
- [`document\binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L23094)
- [`document\binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L23095)
- [`document\binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L23178) — Implement this and define MPACK_CUSTOM_ASSERT to use a custom assertion function.
- [`document\binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L23179)
- [`document\binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/document.lm2#L23180)
- [`document\binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L23194) — Converts an MPack error to a string.
- [`document\binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L23381)
- [`document\binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L23382)
- [`document\binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L23438)
- [`document\binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L23518)
- [`document\binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L23519)
- [`document\binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L23589)
- [`document\binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L23615)
- [`document\binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L23629) — Get string describing an error code.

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

- [`document\binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L22868) — Advance the amount output assuming it was written by the caller.
- [`document\binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L23489)
- [`document\binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L23495)
- [`document\binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L23496)
- [`document\binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L23497)
- [`document\binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L23498) — Places the tree in the given error state, calling the error callback if one is set.
- [`document\binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L23499)
- [`document\binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L23500) — Initializes a tree parser with the given data.
- [`document\binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L23501) — Initializes an MPack tree directly into an error state.
- [`document\binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L23502)
- [`document\binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L23503) — Initializes a tree to parse the given file.
- [`document\binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L23504) — Initializes a tree parser with the given data, using the given node data pool to store the results.
- [`document\binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L23505) — Initializes a tree to parse the given libc FILE.
- [`document\binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L23506) — Initializes a tree parser from an unbounded stream, or a stream of unknown length.
- [`document\binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L23509) — Parses a MessagePack message into a tree of immutable nodes.
- [`document\binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L23510)
- [`document\binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L23511) — Sets the custom pointer to pass to the tree callbacks, such as teardown.
- [`document\binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L23512) — Sets the error function to call when an error is flagged on the tree.
- [`document\binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L23513) — Sets the maximum byte size and maximum number of nodes allowed per message.
- [`document\binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L23514) — Sets the teardown function to call when the tree is destroyed.
- [`document\binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L23515)
- [`document\binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L23516) — Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.
- [`document\binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L23601)
- [`document\binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L23602)
- [`document\binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L23603)
- [`document\binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L23604)
- [`document\binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L23605)
- [`document\binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L23606)
- [`document\binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L23607)

[All operator groups](../operators.en.md)
