# CAN communication

CAN communication — the libcanard library.

[All operator groups](../operators.en.md)

Group: `net\can`.

CAN carries short frames identified by numeric IDs. Configure transport and addressing, queue outgoing data and process received frames. Checksums and type identifiers connect frames to the message format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcanard | [Help](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_libcanard.lm3) | Cyphal/CAN transport and versioned data-type helpers with explicit subscriptions, transfer lifetimes and allocator hooks. |

## Contents

- [Frames and transmission](#purpose-frames)
- [Filters and addressing](#purpose-filters)
- [Channels and options](#purpose-connection)

<a id="purpose-frames"></a>
## Frames and transmission

Frames enter a transmit queue or receive processing with an identifier and payload bytes.

- `net\can\canard_ingest_frame`

<a id="purpose-filters"></a>
## Filters and addressing

A filter selects accepted identifiers; addressing associates frames with nodes and message types.

- `net\can\canard_set_node_id`

<a id="purpose-connection"></a>
## Channels and options

Transport parameters define sizes, identifiers and channel constraints.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\can\canard_destroy`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\can\canard_find_subscription`
- `net\can\canard_pending_ifaces`
- `net\can\canard_poll`
- `net\can\canard_publish_13b`
- `net\can\canard_publish_16b`
- `net\can\canard_refcount_dec`
- `net\can\canard_refcount_inc`
- `net\can\canard_request`
- `net\can\canard_respond`
- `net\can\canard_subscribe_13b`
- `net\can\canard_subscribe_16b`
- `net\can\canard_subscribe_request`
- `net\can\canard_subscribe_response`
- `net\can\canard_unsubscribe`
- `net\can\canard_v0_crc_seed_from_data_type_signature`
- `net\can\canard_v0_publish`
- `net\can\canard_v0_request`
- `net\can\canard_v0_respond`
- `net\can\canard_v0_subscribe`
- `net\can\canard_v0_subscribe_request`
- `net\can\canard_v0_subscribe_response`

<a id="example-capi_15f79afcd27ddaef"></a>
#### Example: `net\can\canard_v0_crc_seed_from_data_type_signature`

Compute the v0 CRC seed for an all-zero 64-bit data-type signature.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_libcanard\capi_15f79afcd27ddaef(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `data_type_signature` | `0` — Unsigned 64-bit data-type signature. |

The example check expects: `12606`.

[LMX example](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx#L61)


### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\can\canard_kind_version`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\can\canard_new`

[All operator groups](../operators.en.md)
