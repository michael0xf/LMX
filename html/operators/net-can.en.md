# CAN communication

CAN communication — the libcanard library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

`self` is the Canard instance. `timestamp` is monotonic reception time in microseconds; `iface_index` selects the interface. `extended_can_id` holds the 29-bit CAN ID, and `can_data` holds the frame payload.

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L269)

<a id="purpose-filters"></a>
## Filters and addressing

A filter selects accepted identifiers; addressing associates frames with nodes and message types.

`self` selects a Canard instance; `node_id` sets its local node ID under the selected protocol version’s rules.

- [`net\can\canard_set_node_id`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L441)

<a id="purpose-connection"></a>
## Channels and options

Transport parameters define sizes, identifiers and channel constraints.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`self` is the Canard instance whose resources are released through its configured memory interface.

- [`net\can\canard_destroy`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L243)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `self`, `subscription`, `vtable`, `user_context`, `obj` | Self holds Canard state; subscription is a subscription object with callbacks supplied by vtable. User_context accompanies an outgoing transfer. Obj is a reference-counted memory span. |
| `deadline`, `transfer_id_timeout` | Deadline is the send deadline and transfer_id_timeout the transfer-ID discrimination interval; both use microseconds. |
| `tx_ready_iface_bitmap`, `iface_bitmap` | Interface bitmasks: tx_ready_iface_bitmap reports transmit readiness; iface_bitmap selects publication interfaces. |
| `kind`, `port_id`, `subject_id`, `service_id`, `server_node_id`, `client_node_id`, `priority`, `transfer_id` | Kind and port_id select a subscription; subject/service IDs identify message/service ports, and node IDs identify request/response recipients. Priority and transfer_id belong to the outgoing transfer. |
| `payload`, `extent` | Payload is the outgoing byte chain. Extent limits the received payload retained in memory, in bytes. |
| `data_type_signature`, `data_type_id`, `crc_seed` | For UAVCAN v0, data_type_id selects a message/service type; data_type_signature is converted into crc_seed for transfer validation. |

- [`net\can\canard_find_subscription`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L255)
- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L315)
- [`net\can\canard_poll`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L327)
- [`net\can\canard_publish_13b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L340)
- [`net\can\canard_publish_16b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L359)
- [`net\can\canard_refcount_dec`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L378)
- [`net\can\canard_refcount_inc`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L391)
- [`net\can\canard_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L403)
- [`net\can\canard_respond`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L422)
- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L454)
- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L471)
- [`net\can\canard_subscribe_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L488)
- [`net\can\canard_subscribe_response`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L505)
- [`net\can\canard_unsubscribe`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L521)
- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L534)
- [`net\can\canard_v0_publish`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L546)
- [`net\can\canard_v0_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L566)
- [`net\can\canard_v0_respond`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L586)
- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L606)
- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L624)
- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L642)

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

`kind` is a Canard transfer kind; the result identifies its protocol version.

- [`net\can\canard_kind_version`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L285)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `self`, `vtable`, `memory` | Self is the object to initialize; vtable supplies Canard callbacks, and memory supplies allocation/deallocation interfaces. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap selects interfaces; tx_queue_capacity sets transmit-queue capacity, and filter_count is the number of hardware filters available for configuration. |
| `prng_seed` | The internal pseudorandom generator seed. |

- [`net\can\canard_new`](../../docs/core_catalog/bindings/control_extra_libcanard.lm3#L297)

[All operator groups](../operators.en.md)
