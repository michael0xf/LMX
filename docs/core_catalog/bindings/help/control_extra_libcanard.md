# control_extra:libcanard — method reference

Pinned source version: `5.0.0`. License: MIT AND CC0-1.0 (embedded splitmix64 algorithm).

<a id="example"></a>
## LMX example · `canard_v0_crc_seed_from_data_type_signature`

In protocol v0 the checksum starts from a value derived from the data type signature. Use a 64-bit all-zero signature.

```lm2
InitialChecksum:
    return: uint16_t
    run:
        const: uint64_t: signature := 0
        return: net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(signature)
```

The result is 12606. It is the starting value for processing the message bytes.

[`canard_v0_crc_seed_from_data_type_signature`](#method-capi_15f79afcd27ddaef)

## Practical examples

- [Serialize a short message into a CAN frame](#scenario-more_systems_canard_frame)

## Function examples

[`canard_destroy`](#worked-capi_6517eaa0e95eb228) · [`canard_ingest_frame`](#worked-capi_458b5233f44f5823) · [`canard_kind_version`](#worked-capi_0429dec83766e5b5) · [`canard_new`](#worked-capi_076a70152a96d111)

[`canard_refcount_dec`](#worked-capi_e3ddba7cf40ddc84) · [`canard_set_node_id`](#worked-capi_746362f4d7058aec)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_6517eaa0e95eb228"></a>
## `canard_destroy`

The application MUST destroy all subscriptions before invoking this (this is asserted). The application MUST also release all retained TX frame views before invoking this. The TX queue will be purged automatically if not empty.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |

```c
void canard_destroy ( canard_t * const self )
```

**Native result:** `void`.

**Call shape [`canard_destroy`](../net.lm2#L1188):**

```lm2
net\can\libcanard\canard_destroy(input_self)
```

<a id="worked-capi_6517eaa0e95eb228"></a>
**LMX example · `canard_destroy`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\can\libcanard\canard_destroy(self)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `canard_destroy`.

**C implementation:** [canard.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1994)

Source: [canard.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-399) · [LMX adapter: net.lm2:1180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1180) · [canard.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-402) · [LMX adapter: net.lm2:1180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1180) · [canard.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-399) · [LMX adapter: net.lm2:1180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1180)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:402 (libcanard: canard_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-402) · [LMX adapter: net.lm2:1180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1180)


<a id="method-capi_73fbbec55f05cc4f"></a>
## `canard_find_subscription`

Returns the installed subscription if found, otherwise NULL. Invalid kind values also return NULL. Complexity is log-time in the subscription set of the requested kind.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `kind` | `const: canard_kind_t` | Transfer kind and protocol generation: message, service request or response in the selected Cyphal/UAVCAN namespace. † |
| `port_id` | `const: uint16_t` | Message subject or service identifier in the namespace selected by kind. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_find_subscription ( const canard_t * const self , const canard_kind_t kind , const uint16_t port_id )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_find_subscription`](../net.lm2#L1804):**

```lm2
net\can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
```

**C implementation:** [canard.c:1843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1843)

Source: [canard.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-540) · [LMX adapter: net.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1791) · [canard.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-542) · [LMX adapter: net.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1791) · [canard.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-540) · [LMX adapter: net.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1791)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:542 (libcanard: canard_find_subscription)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-542) · [LMX adapter: net.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1791)


<a id="method-capi_458b5233f44f5823"></a>
## `canard_ingest_frame`

True if successfully processed, false if any of the arguments are invalid. Other failures are reported via the counters. This function should not be invoked from the callbacks. Subscription callbacks may run synchronously before this function returns. The lifetime of can_data can end after this function returns. Dominant steady-state cost is log-time subscription/session lookup; RX memory is allocated only when new state is needed, and multi-frame payload ownership is transferred via origin.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `timestamp` | `const: canard_us_t` | Reception time of the supplied CAN frame, on the monotonic microsecond clock. † |
| `iface_index` | `const: uint_least8_t` | Index of the CAN interface on which this frame was received. † |
| `extended_can_id` | `const: uint32_t` | Extended CAN arbitration identifier carried by the received frame. † |
| `can_data` | `const: canard_bytes_t` | Byte span containing the received CAN frame payload. † |

**LMX result type:** `native_bool`.

```c
bool canard_ingest_frame ( canard_t * const self , const canard_us_t timestamp , const uint_least8_t iface_index , const uint32_t extended_can_id , const canard_bytes_t can_data )
```

**Native result:** `bool`.

**Call shape [`canard_ingest_frame`](../net.lm2#L1631):**

```lm2
net\can\libcanard\canard_ingest_frame(input_self input_timestamp input_iface_index input_extended_can_id input_can_data)
```

<a id="worked-capi_458b5233f44f5823"></a>
**LMX example · `canard_ingest_frame`**

Record the answer from `canard_ingest_frame` and count true results.

```lm2
int: matches := 0
native_bool: flag := net\can\libcanard\canard_ingest_frame(self timestamp iface_index extended_can_id can_data)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [canard.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2071)

Source: [canard.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-422) · [LMX adapter: net.lm2:1613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1613) · [canard.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-429) · [LMX adapter: net.lm2:1613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1613) · [canard.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-422) · [LMX adapter: net.lm2:1613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1613)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:429 (libcanard: canard_ingest_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-429) · [LMX adapter: net.lm2:1613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1613)


<a id="method-capi_0429dec83766e5b5"></a>
## `canard_kind_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kind` | `const: canard_kind_t` | Transfer kind and protocol generation: message, service request or response in the selected Cyphal/UAVCAN namespace. † |

**LMX result type:** `uint_least8_t`.

```c
static inline uint_least8_t canard_kind_version ( const canard_kind_t kind )
```

**Native result:** `uint_least8_t`.

**Call shape [`canard_kind_version`](../net.lm2#L1231):**

```lm2
net\can\libcanard\canard_kind_version(input_kind)
```

<a id="worked-capi_0429dec83766e5b5"></a>
**LMX example · `canard_kind_version`**

Collect the inputs of `canard_kind_version` in one method description.

```lm2
ReadCanardKindVersion:
    const: net\can\libcanard\canard_kind_t: kind
    return: uint_least8_t
    run:
        return: net\can\libcanard\canard_kind_version(kind)
```

Calling `run` yields a `uint_least8_t` value that another method of the same input type can receive.

**Implementation in header:** [canard.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1225)

Source: [canard.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:107 (libcanard: canard_kind_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1225)


<a id="method-capi_076a70152a96d111"></a>
## `canard_new`

The TX queue is shared between all redundant interfaces with deduplication (each frame is enqueued only once). The capacity set here is therefore the total capacity across all interfaces.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `vtable` | `const: @canard_vtable_t` | Transport callbacks implementing time, frame transmission and CAN acceptance-filter configuration. † |
| `memory` | `const: canard_mem_set_t` | Memory-resource set supplying allocations for transport queues, receive sessions and payload storage. † |
| `iface_bitmap` | `const: uint_least8_t` | Bit mask selecting CAN interfaces; it is restricted to the interfaces enabled on this transport instance. † |
| `tx_queue_capacity` | `const: size_t` | Maximum queued transmission workload, measured in CAN frames across all interfaces. † |
| `prng_seed` | `const: uint64_t` | Seed for the transport pseudo-random state used by automatic node-ID selection; distinct nodes should use distinct seeds. † |
| `filter_count` | `const: size_t` | Number of CAN acceptance filters available to the transport for its subscriptions. † |

**LMX result type:** `native_bool`.

```c
bool canard_new ( canard_t * const self , const canard_vtable_t * const vtable , const canard_mem_set_t memory , const uint_least8_t iface_bitmap , const size_t tx_queue_capacity , const uint64_t prng_seed , const size_t filter_count )
```

**Native result:** `bool`.

**Call shape [`canard_new`](../net.lm2#L1754):**

```lm2
net\can\libcanard\canard_new(input_self input_vtable input_memory input_iface_bitmap input_tx_queue_capacity input_prng_seed input_filter_count)
```

<a id="worked-capi_076a70152a96d111"></a>
**LMX example · `canard_new`**

Record the answer from `canard_new` and count true results.

```lm2
int: matches := 0
native_bool: flag := net\can\libcanard\canard_new(self vtable memory iface_bitmap tx_queue_capacity prng_seed filter_count)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

The PRNG seed must be likely to be distinct per node on the network; it may be a constant value.
In the absence of a true RNG, a good way to obtain the seed is to use a unique hardware identifier hashed
down to 64 bits with a good hash, e.g., rapidhash.

The local node-ID will be chosen randomly by default, and the stack will monitor the network for node-ID occupancy
and collisions, and will automatically migrate to a free node-ID shall a collision be detected.
If manual allocation is desired, use the corresponding function to set the node-ID after initialization.

The filter count is the number of CAN acceptance filters that the stack can utilize. It is possible to pass zero
filters if filtering is unneeded/unsupported. When the number of active subscriptions exceeds the number of
available filters, filter coalescence is performed, which however has a high complexity bound; it is thus
recommended that the number of filters is either large enough to accommodate all subscriptions,
or small enough in the single digits where the coalescence load remains low. The filter configuration is
recomputed and applied on every poll() following a change in the subscription set or local node-ID.

Steady-state heap use is O(queued TX transfers + queued TX frames + active RX sessions + RX slots).
Each RX slot is bounded by the subscription extent; filter recomputation may dominate only if coalescence is needed.

CAN FD mode is selected by default for outgoing frames; override the fd flag to change the mode if needed.

iface_bitmap is the set of interfaces available on this node; every enqueue interface bitmap is ANDed with it,
so a transfer targeting only unavailable interfaces is enqueued nowhere. Zero makes the node listen-only (no TX).
It may use only the CANARD_IFACE_COUNT least significant bits.

Returns true on success, false if any of the parameters are invalid.

</details>

**C implementation:** [canard.c:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1964)

Source: [canard.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-363) · [LMX adapter: net.lm2:1728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1728) · [canard.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-391) · [LMX adapter: net.lm2:1728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1728) · [canard.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-363) · [LMX adapter: net.lm2:1728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1728)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:391 (libcanard: canard_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-391) · [LMX adapter: net.lm2:1728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1728)

<a id="scenario-more_systems_canard_frame"></a>
**Serialize a short message into a CAN frame**

Create a Cyphal/CAN node with ID 11 and queue a three-byte payload. A callback copies the completed frame into memory instead of hardware.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/control_extra_libcanard.lm2"

MoreSystemsCanardFrame:
    return: int
    run:
        CanardNative\Bus: bus
        Standard\memset(@bus 0 sizeof(bus))
        CanardNative\Allocator: allocator
        CanardNative\configureAllocator(@allocator)
        CanardNative\Memory: memory
        memory\vtable := @allocator
        memory\context := @bus
        CanardNative\Resources: resources
        resources\tx_transfer := memory
        resources\tx_frame := memory
        resources\rx_session := memory
        resources\rx_payload := memory
        resources\rx_filters := memory
        CanardNative\Callbacks: callbacks
        CanardNative\configureCallbacks(@callbacks)
        CanardNative\Node: node
        Standard\assert(net\can\libcanard\canard_new(@node @callbacks resources 1 8 123 0))
        node\user_context := @bus
        node\tx\fd := 0
        Standard\assert(net\can\libcanard\canard_set_node_id(@node 11))
        []uchar: payload := [10 20 30]
        CanardNative\Payload: data
        data\bytes\size := 3
        data\bytes\data := @payload[0]
        data\next := 0
        Standard\assert(net\can\libcanard\canard_publish_13b(@node 2000 1 CanardNative\canard_prio_nominal() 123 7 data 0))
        Standard\assert(net\can\libcanard\canard_pending_ifaces(@node) = 1)
        net\can\libcanard\canard_poll(@node 1)
        Standard\assert(net\can\libcanard\canard_pending_ifaces(@node) = 0 && bus\count = 1 && bus\size = 4)
        Standard\assert(Standard\memcmp(bus\bytes @payload[0] 3) = 0 && bus\bytes[3] = 0xe7)
        net\can\libcanard\canard_destroy(@node)
        Standard\assert(bus\allocations = 0)
        Standard\puts("CAN frame: 0A 14 1E E7; queue drained")
        return: 0
```

After poll the queue is empty: the frame contains three payload bytes and tail 0xE7, marking start, end and transfer ID 7. Destroying the node releases every allocation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f2b5fba630c4bf1f"></a>
## `canard_pending_ifaces`

Returns a bitmap of interfaces that have pending transmissions. This is useful for IO multiplexing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |

**LMX result type:** `uint_least8_t`.

```c
uint_least8_t canard_pending_ifaces ( const canard_t * const self )
```

**Native result:** `uint_least8_t`.

**Call shape [`canard_pending_ifaces`](../net.lm2#L1243):**

```lm2
net\can\libcanard\canard_pending_ifaces(input_self)
```

**C implementation:** [canard.c:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-870)

Source: [canard.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-419) · [LMX adapter: net.lm2:1236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1236) · [canard.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-420) · [LMX adapter: net.lm2:1236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1236) · [canard.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-419) · [LMX adapter: net.lm2:1236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:420 (libcanard: canard_pending_ifaces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-420) · [LMX adapter: net.lm2:1236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1236)


<a id="method-capi_0fa886432a59bebe"></a>
## `canard_poll`

This must be invoked periodically to ensure liveliness. The function must be called asap once any of the interfaces for which there are pending outgoing transfers become writable, and not less frequently than once in a few milliseconds. The invocation rate defines the resolution of deadline handling. Work is proportional to expired/pending TX work; dirty RX filters may add subscription-dependent one-time cost. This is also where deferred hardware filter reconfiguration is attempted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `tx_ready_iface_bitmap` | `const: uint_least8_t` | Bit mask of CAN interfaces currently ready to accept frames for transmission. † |

```c
void canard_poll ( canard_t * const self , const uint_least8_t tx_ready_iface_bitmap )
```

**Native result:** `void`.

**Call shape [`canard_poll`](../net.lm2#L1786):**

```lm2
net\can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
```

**C implementation:** [canard.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2023)

Source: [canard.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-411) · [LMX adapter: net.lm2:1775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775) · [canard.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-417) · [LMX adapter: net.lm2:1775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775) · [canard.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-411) · [LMX adapter: net.lm2:1775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:417 (libcanard: canard_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-417) · [LMX adapter: net.lm2:1775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775)


<a id="method-capi_8a00fee45bf17b3d"></a>
## `canard_publish_13b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `iface_bitmap` | `const: uint_least8_t` | Bit mask selecting CAN interfaces; it is restricted to the interfaces enabled on this transport instance. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `subject_id` | `const: uint16_t` | Cyphal message subject identifier in the 13-bit or 16-bit namespace selected by this operation. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_publish_13b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_publish_13b`](../net.lm2#L1663):**

```lm2
net\can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

**C implementation:** [canard.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-916)

Source: [canard.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-465) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:465 (libcanard: canard_publish_13b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-465) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636)


<a id="method-capi_e58831eb81f471a7"></a>
## `canard_publish_16b`

Enqueue a message transfer on the specified interfaces. Use CANARD_IFACE_BITMAP_ALL to send on all interfaces. The bitmap is ANDed with the node's available interfaces set at init; a transfer targeting no available interface is enqueued nowhere and false is returned. Message ordering observed on the bus is guaranteed per subject as long as the priority of later messages is not higher (numerically not lower) than that of earlier messages. The context is passed into the tx() vtable function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `iface_bitmap` | `const: uint_least8_t` | Bit mask selecting CAN interfaces; it is restricted to the interfaces enabled on this transport instance. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `subject_id` | `const: uint16_t` | Cyphal message subject identifier in the 13-bit or 16-bit namespace selected by this operation. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_publish_16b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_publish_16b`](../net.lm2#L1687):**

```lm2
net\can\libcanard\canard_publish_16b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

<details>
<summary>Details from the library documentation</summary>

Cost is roughly linear in the number of emitted CAN frames plus log-time queue indexing.
Memory use is one TX transfer object plus one shared TX frame object per emitted CAN frame.

Returns true on success; false on invalid arguments, OOM, TX queue exhaustion, or no available interface.
See err.oom and err.tx_capacity for OOM/capacity failures; a drop because no requested interface is available
increments no counter.

</details>

**C implementation:** [canard.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-881)

Source: [canard.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-444) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636) · [canard.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-457) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636) · [canard.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-444) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:457 (libcanard: canard_publish_16b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-457) · [LMX adapter: net.lm2:1636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1636)


<a id="method-capi_e3ddba7cf40ddc84"></a>
## `canard_refcount_dec`

Release a TX frame retained earlier. self shall own the underlying tx_frame resource. This is not applicable to RX payload views.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `obj` | `const: canard_bytes_t` | Reference-counted view of an outgoing CAN frame retained across the tx callback. † |

```c
void canard_refcount_dec ( canard_t * const self , const canard_bytes_t obj )
```

**Native result:** `void`.

**Call shape [`canard_refcount_dec`](../net.lm2#L1474):**

```lm2
net\can\libcanard\canard_refcount_dec(input_self input_obj)
```

<a id="worked-capi_e3ddba7cf40ddc84"></a>
**LMX example · `canard_refcount_dec`**

Count calls to `canard_refcount_dec` while processing the next item.

```lm2
if: hasItem
    net\can\libcanard\canard_refcount_dec(self obj)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [canard.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-388)

Source: [canard.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-440) · [LMX adapter: net.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1465) · [canard.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-442) · [LMX adapter: net.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1465) · [canard.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-440) · [LMX adapter: net.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1465)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:442 (libcanard: canard_refcount_dec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-442) · [LMX adapter: net.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1465)


<a id="method-capi_e575c723ba17d47c"></a>
## `canard_refcount_inc`

Retain a TX frame view obtained from tx() so it may outlive the callback and the TX queue entry. The retained view must be released before canard_destroy() is invoked on the owning instance. This is not applicable to RX payload views.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const: canard_bytes_t` | Reference-counted view of an outgoing CAN frame retained across the tx callback. † |

```c
void canard_refcount_inc ( const canard_bytes_t obj )
```

**Native result:** `void`.

**Call shape [`canard_refcount_inc`](../net.lm2#L1220):**

```lm2
net\can\libcanard\canard_refcount_inc(input_obj)
```

**C implementation:** [canard.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-379)

Source: [canard.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-435) · [LMX adapter: net.lm2:1213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1213) · [canard.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-438) · [LMX adapter: net.lm2:1213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1213) · [canard.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-435) · [LMX adapter: net.lm2:1213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:438 (libcanard: canard_refcount_inc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-438) · [LMX adapter: net.lm2:1213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1213)


<a id="method-capi_f80451e2c334d396"></a>
## `canard_request`

Enqueue a service request on all ifaces; other semantics, failure modes, and memory model match canard_publish().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `service_id` | `const: uint16_t` | Identifier of the Cyphal service whose request or response is transmitted or subscribed to. † |
| `server_node_id` | `const: uint_least8_t` | Destination node ID of the server receiving this service request. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_request`](../net.lm2#L1539):**

```lm2
net\can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
```

**C implementation:** [canard.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-960)

Source: [canard.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-474) · [LMX adapter: net.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1511) · [canard.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-475) · [LMX adapter: net.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1511) · [canard.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-474) · [LMX adapter: net.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1511)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:475 (libcanard: canard_request)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-475) · [LMX adapter: net.lm2:1511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1511)


<a id="method-capi_ad6fb6be0c2e7b5c"></a>
## `canard_respond`

Enqueue a service response on all ifaces; other semantics, failure modes, and memory model match canard_publish().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `service_id` | `const: uint16_t` | Identifier of the Cyphal service whose request or response is transmitted or subscribed to. † |
| `client_node_id` | `const: uint_least8_t` | Destination node ID of the client receiving this service response. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_respond`](../net.lm2#L1507):**

```lm2
net\can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
```

**C implementation:** [canard.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-973)

Source: [canard.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-484) · [LMX adapter: net.lm2:1479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1479) · [canard.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-485) · [LMX adapter: net.lm2:1479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1479) · [canard.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-484) · [LMX adapter: net.lm2:1479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:485 (libcanard: canard_respond)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-485) · [LMX adapter: net.lm2:1479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1479)


<a id="method-capi_746362f4d7058aec"></a>
## `canard_set_node_id`

This can be invoked after initialization to manually assign the desired node-ID. This does not disable the occupancy/collision monitoring; the assigned ID will be changed if a collision is found. Started multi-frame TX continuations are canceled and filter reconfiguration is scheduled at next canard_poll(). Anonymous node-ID is not allowed. Zero is fine only if compatibility with legacy protocol is not needed. Returns false if any of the arguments are invalid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `node_id` | `const: uint_least8_t` | Node identifier to assign to the local CAN transport instance. † |

**LMX result type:** `native_bool`.

```c
bool canard_set_node_id ( canard_t * const self , const uint_least8_t node_id )
```

**Native result:** `bool`.

**Call shape [`canard_set_node_id`](../net.lm2#L1771):**

```lm2
net\can\libcanard\canard_set_node_id(input_self input_node_id)
```

<a id="worked-capi_746362f4d7058aec"></a>
**LMX example · `canard_set_node_id`**

Record the answer from `canard_set_node_id` and count true results.

```lm2
int: matches := 0
native_bool: flag := net\can\libcanard\canard_set_node_id(self node_id)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [canard.c:2010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2010)

Source: [canard.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-404) · [LMX adapter: net.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1759) · [canard.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-409) · [LMX adapter: net.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1759) · [canard.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-404) · [LMX adapter: net.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1759)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:409 (libcanard: canard_set_node_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-409) · [LMX adapter: net.lm2:1759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1759)


<a id="method-capi_429562ab10d6ee24"></a>
## `canard_subscribe_13b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `subject_id` | `const: uint16_t` | Cyphal message subject identifier in the 13-bit or 16-bit namespace selected by this operation. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `transfer_id_timeout` | `const: canard_us_t` | Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_13b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_13b`](../net.lm2#L1326):**

```lm2
net\can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

**C implementation:** [canard.c:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1801)

Source: [canard.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-510) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:510 (libcanard: canard_subscribe_13b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-510) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305)


<a id="method-capi_9818ddd012a577a6"></a>
## `canard_subscribe_16b`

Register a new subscription on a subject with 13-bit or 16-bit ID. There may be at most one subscription per subject-ID under each ID size; IDs of different sizes do not collide. The subscription instance must not be moved while in use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `subject_id` | `const: uint16_t` | Cyphal message subject identifier in the 13-bit or 16-bit namespace selected by this operation. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `transfer_id_timeout` | `const: canard_us_t` | Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_16b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_16b`](../net.lm2#L1345):**

```lm2
net\can\libcanard\canard_subscribe_16b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

<details>
<summary>Details from the library documentation</summary>

The extent specifies the maximum message size that can be received from the subject; longer messages will be
truncated per the implicit truncation rule (see the Spec).
Subscription updates are log-time; per-remote RX session state is allocated lazily on demand.

Returns the passed subscription on success, the incumbent if there is already a subscription for the same subject,
or NULL if any of the arguments are invalid. Clobbers the passed subscription on failure.

</details>

**C implementation:** [canard.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1790)

Source: [canard.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-494) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305) · [canard.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-504) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305) · [canard.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-494) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:504 (libcanard: canard_subscribe_16b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-504) · [LMX adapter: net.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1305)


<a id="method-capi_33b0b9606b7943bd"></a>
## `canard_subscribe_request`

Unicast transfers in Cyphal/CAN v1.1 are supposed to be modeled as requests to service-ID 511, with a 128-element array of transfer-ID counters, one per remote. Some large nonzero transfer-ID timeout is required to satisfy the deduplication requirement. This is outside of the scope of this library so it's not implemented here. There may be at most one request subscription per service-ID. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `service_id` | `const: uint16_t` | Identifier of the Cyphal service whose request or response is transmitted or subscribed to. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `transfer_id_timeout` | `const: canard_us_t` | Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_request`](../net.lm2#L1301):**

```lm2
net\can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
```

**C implementation:** [canard.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1819)

Source: [canard.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-517) · [LMX adapter: net.lm2:1276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1276) · [canard.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-523) · [LMX adapter: net.lm2:1276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1276) · [canard.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-517) · [LMX adapter: net.lm2:1276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1276)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:523 (libcanard: canard_subscribe_request)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-523) · [LMX adapter: net.lm2:1276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1276)


<a id="method-capi_9b821bbc59d88c26"></a>
## `canard_subscribe_response`

There may be at most one response subscription per service-ID. Response transfers necessarily have a zero transfer-ID timeout: https://github.com/OpenCyphal/libcanard/issues/247. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `service_id` | `const: uint16_t` | Identifier of the Cyphal service whose request or response is transmitted or subscribed to. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_response`](../net.lm2#L1402):**

```lm2
net\can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
```

**C implementation:** [canard.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1832)

Source: [canard.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-530) · [LMX adapter: net.lm2:1381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1381) · [canard.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-534) · [LMX adapter: net.lm2:1381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1381) · [canard.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-530) · [LMX adapter: net.lm2:1381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1381)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:534 (libcanard: canard_subscribe_response)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-534) · [LMX adapter: net.lm2:1381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1381)


<a id="method-capi_273567bd55378b53"></a>
## `canard_unsubscribe`

This can be used to undo all kinds of subscriptions, incl. v0. Complexity is log-time in the subscription set plus linear in the number of remote sessions owned by it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |

```c
void canard_unsubscribe ( canard_t * const self , canard_subscription_t * const subscription )
```

**Native result:** `void`.

**Call shape [`canard_unsubscribe`](../net.lm2#L1271):**

```lm2
net\can\libcanard\canard_unsubscribe(input_self input_subscription)
```

**C implementation:** [canard.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1891)

Source: [canard.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-546) · [LMX adapter: net.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1261) · [canard.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-548) · [LMX adapter: net.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1261) · [canard.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-546) · [LMX adapter: net.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1261)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:548 (libcanard: canard_unsubscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-548) · [LMX adapter: net.lm2:1261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1261)


<a id="method-capi_15f79afcd27ddaef"></a>
## `canard_v0_crc_seed_from_data_type_signature`

Computes the CRC-16/CCITT-FALSE checksum of the data type signature in the little-endian byte order. This value is then used to seed the transfer CRC for UAVCAN v0 and DroneCAN transfers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_type_signature` | `const: uint64_t` | 64-bit legacy data-type signature from which the transfer-CRC seed is derived. † |

**LMX result type:** `uint16_t`.

```c
uint16_t canard_v0_crc_seed_from_data_type_signature ( const uint64_t data_type_signature )
```

**Native result:** `uint16_t`.

**Call shape [`canard_v0_crc_seed_from_data_type_signature`](../net.lm2#L1256):**

```lm2
net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
```

**C implementation:** [canard.c:2097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2097)

Source: [canard.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-655) · [LMX adapter: net.lm2:1248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1248) · [canard.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-657) · [LMX adapter: net.lm2:1248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1248) · [canard.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-655) · [LMX adapter: net.lm2:1248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:657 (libcanard: canard_v0_crc_seed_from_data_type_signature)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-657) · [LMX adapter: net.lm2:1248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1248)


<a id="method-capi_27e9f985243c6dff"></a>
## `canard_v0_publish`

--------------------------------- UAVCAN v0 & DroneCAN legacy compatibility API ---------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `iface_bitmap` | `const: uint_least8_t` | Bit mask selecting CAN interfaces; it is restricted to the interfaces enabled on this transport instance. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `data_type_id` | `const: uint16_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_v0_publish ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t data_type_id , const uint16_t crc_seed , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_v0_publish`](../net.lm2#L1723):**

```lm2
net\can\libcanard\canard_v0_publish(input_self input_deadline input_iface_bitmap input_priority input_data_type_id input_crc_seed input_transfer_id input_payload input_user_context)
```

<details>
<summary>Details from the library documentation</summary>

ATTENTION: Due to the v0 design, the problem of protocol version detection for correct frame parsing given
multi-frame transfers is undecidable without imposing constraints on the network configuration.

The core problem is that the protocol version is encoded in the initial state of the toggle bit, which is
by definition only observable in the first frame of a transfer; if there happen to be concurrent multi-frame
transfers emitted by the same node under the same transfer-ID under different versions, and their port-IDs
(and in the case of service transfers also the destination node-IDs, with a 1-bit bias) happen to alias
pathologically, remote subscribers will observe the two frame sequences as belonging to the same transfer.

Various heuristics exist, but due to intricate edge cases no robust solution exists for the general case.
The recommended solution is to adopt at least one of the following constraints on the network configuration:

- A single node-ID can only emit transfers of any single protocol version. The disambiguation problem is addressed
by the fact that the multi-frame reassembly state machine necessarily indexes states by the remote node-ID
(this is not an implementation detail but a requirement from the Specification of both UAVCAN v0 and Cyphal/CAN).
The first frame of any transfer is only accepted if the protocol version matches (it is observable reliably
in this case); subsequent frames even if aliased will not cause data corruption because without the start frame
the transfer will not be accepted. An application may maintain more than one node-ID with multiple canard_t.

- A single node-ID may emit transfers of both versions simultaneously as long as the resulting CAN IDs do not alias.
For example, if a v0 data type ID is chosen such that it maps a 1-bit onto a reserved 0-bit of the v1 CAN ID,
no ambiguity will occur.

The above concerns only data emission. It is always safe to receive transfers of any version from any node as long
as the above emission constraints are satisfied.

The legacy UAVCAN v0 protocol has 5-bit priority, which is obtained from 3-bit priority by left-shifting.

All legacy transfers are always sent in Classic CAN mode regardless of the FD flag.

To obtain the CRC seed, use canard_v0_crc_seed_from_data_type_signature(); if the payload does not exceed 7 bytes,
the CRC seed can be arbitrary since it is not needed for single-frame transfers.
The interface bitmap is ANDed with the node's available interfaces set at init, as in canard_publish().
Returns true on success; false on invalid arguments, OOM, TX queue exhaustion, or no available interface.
A nonzero local node-ID is required.

</details>

**C implementation:** [canard.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-986)

Source: [canard.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-550) · [LMX adapter: net.lm2:1692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1692) · [canard.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-587) · [LMX adapter: net.lm2:1692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1692) · [canard.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-550) · [LMX adapter: net.lm2:1692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1692)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:587 (libcanard: canard_v0_publish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-587) · [LMX adapter: net.lm2:1692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1692)


<a id="method-capi_83b69a62541fde90"></a>
## `canard_v0_request`

Enqueue a legacy v0 service request on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `data_type_id` | `const: uint_least8_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `server_node_id` | `const: uint_least8_t` | Destination node ID of the server receiving this service request. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_v0_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_v0_request`](../net.lm2#L1608):**

```lm2
net\can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
```

**C implementation:** [canard.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1031)

Source: [canard.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-597) · [LMX adapter: net.lm2:1578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1578) · [canard.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-599) · [LMX adapter: net.lm2:1578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1578) · [canard.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-597) · [LMX adapter: net.lm2:1578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1578)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:599 (libcanard: canard_v0_request)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-599) · [LMX adapter: net.lm2:1578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1578)


<a id="method-capi_c407748969543ebf"></a>
## `canard_v0_respond`

Enqueue a legacy v0 service response on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `deadline` | `const: canard_us_t` | Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it. † |
| `priority` | `const: canard_prio_t` | Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t. † |
| `data_type_id` | `const: uint_least8_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `client_node_id` | `const: uint_least8_t` | Destination node ID of the client receiving this service response. † |
| `transfer_id` | `const: uint_least8_t` | Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers. † |
| `payload` | `const: canard_bytes_chain_t` | Chain of byte spans containing the serialized application payload to transmit. † |
| `user_context` | `const: @` | Application context associated with the outgoing transfer and passed to the transport tx callback. † |

**LMX result type:** `native_bool`.

```c
bool canard_v0_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_v0_respond`](../net.lm2#L1574):**

```lm2
net\can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
```

**C implementation:** [canard.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1045)

Source: [canard.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-609) · [LMX adapter: net.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1544) · [canard.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-611) · [LMX adapter: net.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1544) · [canard.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-609) · [LMX adapter: net.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1544)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:611 (libcanard: canard_v0_respond)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-611) · [LMX adapter: net.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1544)


<a id="method-capi_e5d59546f2ec7acf"></a>
## `canard_v0_subscribe`

Register a legacy v0 message subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b(). Anonymous v0 messages carry only the 2 low data-type-ID bits, so only data_type_id in [0,3] can receive them.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `data_type_id` | `const: uint16_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `transfer_id_timeout` | `const: canard_us_t` | Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe`](../net.lm2#L1376):**

```lm2
net\can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

**C implementation:** [canard.c:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1850)

Source: [canard.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-621) · [LMX adapter: net.lm2:1350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1350) · [canard.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-625) · [LMX adapter: net.lm2:1350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1350) · [canard.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-621) · [LMX adapter: net.lm2:1350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1350)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:625 (libcanard: canard_v0_subscribe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-625) · [LMX adapter: net.lm2:1350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1350)


<a id="method-capi_73faa8fb783953bc"></a>
## `canard_v0_subscribe_request`

Register a legacy v0 request subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `data_type_id` | `const: uint_least8_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `transfer_id_timeout` | `const: canard_us_t` | Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe_request`](../net.lm2#L1432):**

```lm2
net\can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

**C implementation:** [canard.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1862)

Source: [canard.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-633) · [LMX adapter: net.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1407) · [canard.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-636) · [LMX adapter: net.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1407) · [canard.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-633) · [LMX adapter: net.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:636 (libcanard: canard_v0_subscribe_request)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-636) · [LMX adapter: net.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1407)


<a id="method-capi_842d7fafd0c42c74"></a>
## `canard_v0_subscribe_response`

Register a legacy v0 response subscription. Response transfers necessarily have a zero transfer-ID timeout. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const: @canard_t` | Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration. † |
| `subscription` | `const: @canard_subscription_t` | Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions. † |
| `data_type_id` | `const: uint_least8_t` | Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service. † |
| `crc_seed` | `const: uint16_t` | Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN. † |
| `extent` | `const: size_t` | Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract. † |
| `vtable` | `const: @canard_subscription_vtable_t` | Receive-subscription callbacks invoked for received transfers and their associated payload handling. † |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe_response`](../net.lm2#L1460):**

```lm2
net\can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
```

**C implementation:** [canard.c:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1880)

Source: [canard.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-644) · [LMX adapter: net.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1437) · [canard.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-648) · [LMX adapter: net.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1437) · [canard.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-644) · [LMX adapter: net.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1437)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:648 (libcanard: canard_v0_subscribe_response)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-648) · [LMX adapter: net.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1437)
