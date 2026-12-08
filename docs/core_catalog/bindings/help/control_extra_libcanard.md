# control_extra:libcanard — method reference

Pinned source version: `5.0.0`. License: MIT AND CC0-1.0 (embedded splitmix64 algorithm).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_6517eaa0e95eb228"></a>
## `canard_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |

```c
void canard_destroy ( canard_t * const self )
```

The application MUST destroy all subscriptions before invoking this (this is asserted). The application MUST also release all retained TX frame views before invoking this. The TX queue will be purged automatically if not empty.

**Native result:** `void`.

**Call shape [`canard_destroy`](../net.lm2#L1157):**

```lm2
net\can\libcanard\canard_destroy(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:399](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L399) · [canard.h:402](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_destroy](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L402)


<a id="method-capi_73fbbec55f05cc4f"></a>
## `canard_find_subscription`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const_canard_t_ptr_const` | — |
| `kind` | `const_canard_kind_t` | — |
| `port_id` | `const_uint16_t` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_find_subscription ( const canard_t * const self , const canard_kind_t kind , const uint16_t port_id )
```

Returns the installed subscription if found, otherwise NULL. Invalid kind values also return NULL. Complexity is log-time in the subscription set of the requested kind.

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_find_subscription`](../net.lm2#L1742):**

```lm2
net\can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:540](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L540) · [canard.h:542](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_find_subscription](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L542)


<a id="method-capi_458b5233f44f5823"></a>
## `canard_ingest_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `timestamp` | `const_canard_us_t` | — |
| `iface_index` | `const_uint_least8_t` | — |
| `extended_can_id` | `const_uint32_t` | — |
| `can_data` | `const_canard_bytes_t` | — |

**LMX result type:** `native_bool`.

```c
bool canard_ingest_frame ( canard_t * const self , const canard_us_t timestamp , const uint_least8_t iface_index , const uint32_t extended_can_id , const canard_bytes_t can_data )
```

True if successfully processed, false if any of the arguments are invalid. Other failures are reported via the counters. This function should not be invoked from the callbacks. Subscription callbacks may run synchronously before this function returns. The lifetime of can_data can end after this function returns. Dominant steady-state cost is log-time subscription/session lookup; RX memory is allocated only when new state is needed, and multi-frame payload ownership is transferred via origin.

**Native result:** `bool`.

**Call shape [`canard_ingest_frame`](../net.lm2#L1605):**

```lm2
net\can\libcanard\canard_ingest_frame(input_self input_timestamp input_iface_index input_extended_can_id input_can_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:422](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L422) · [canard.h:429](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_ingest_frame](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L429)


<a id="method-capi_0429dec83766e5b5"></a>
## `canard_kind_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kind` | `const_canard_kind_t` | — |

**LMX result type:** `uint_least8_t`.

```c
static inline uint_least8_t canard_kind_version ( const canard_kind_t kind )
```

**Native result:** `uint_least8_t`.

**Call shape [`canard_kind_version`](../net.lm2#L1209):**

```lm2
net\can\libcanard\canard_kind_version(input_kind)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:107](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_kind_version](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L107)


<a id="method-capi_076a70152a96d111"></a>
## `canard_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `vtable` | `const_canard_vtable_t_ptr_const` | — |
| `memory` | `const_canard_mem_set_t` | — |
| `iface_bitmap` | `const_uint_least8_t` | — |
| `tx_queue_capacity` | `const_size_t` | — |
| `prng_seed` | `const_uint64_t` | — |
| `filter_count` | `const_size_t` | — |

**LMX result type:** `native_bool`.

```c
bool canard_new ( canard_t * const self , const canard_vtable_t * const vtable , const canard_mem_set_t memory , const uint_least8_t iface_bitmap , const size_t tx_queue_capacity , const uint64_t prng_seed , const size_t filter_count )
```

The TX queue is shared between all redundant interfaces with deduplication (each frame is enqueued only once). The capacity set here is therefore the total capacity across all interfaces.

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

**Native result:** `bool`.

**Call shape [`canard_new`](../net.lm2#L1697):**

```lm2
net\can\libcanard\canard_new(input_self input_vtable input_memory input_iface_bitmap input_tx_queue_capacity input_prng_seed input_filter_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:363](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L363) · [canard.h:391](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_new](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L391)


<a id="method-capi_f2b5fba630c4bf1f"></a>
## `canard_pending_ifaces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `const_canard_t_ptr_const` | — |

**LMX result type:** `uint_least8_t`.

```c
uint_least8_t canard_pending_ifaces ( const canard_t * const self )
```

Returns a bitmap of interfaces that have pending transmissions. This is useful for IO multiplexing.

**Native result:** `uint_least8_t`.

**Call shape [`canard_pending_ifaces`](../net.lm2#L1260):**

```lm2
net\can\libcanard\canard_pending_ifaces(input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:419](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L419) · [canard.h:420](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_pending_ifaces](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L420)


<a id="method-capi_0fa886432a59bebe"></a>
## `canard_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `tx_ready_iface_bitmap` | `const_uint_least8_t` | — |

```c
void canard_poll ( canard_t * const self , const uint_least8_t tx_ready_iface_bitmap )
```

This must be invoked periodically to ensure liveliness. The function must be called asap once any of the interfaces for which there are pending outgoing transfers become writable, and not less frequently than once in a few milliseconds. The invocation rate defines the resolution of deadline handling. Work is proportional to expired/pending TX work; dirty RX filters may add subscription-dependent one-time cost. This is also where deferred hardware filter reconfiguration is attempted.

**Native result:** `void`.

**Call shape [`canard_poll`](../net.lm2#L1726):**

```lm2
net\can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:411](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L411) · [canard.h:417](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_poll](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L417)


<a id="method-capi_8a00fee45bf17b3d"></a>
## `canard_publish_13b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `iface_bitmap` | `const_uint_least8_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `subject_id` | `const_uint16_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_publish_13b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

**Native result:** `bool`.

**Call shape [`canard_publish_13b`](../net.lm2#L1629):**

```lm2
net\can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:465](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_publish_13b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L465)


<a id="method-capi_e58831eb81f471a7"></a>
## `canard_publish_16b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `iface_bitmap` | `const_uint_least8_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `subject_id` | `const_uint16_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_publish_16b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Enqueue a message transfer on the specified interfaces. Use CANARD_IFACE_BITMAP_ALL to send on all interfaces. The bitmap is ANDed with the node's available interfaces set at init; a transfer targeting no available interface is enqueued nowhere and false is returned. Message ordering observed on the bus is guaranteed per subject as long as the priority of later messages is not higher (numerically not lower) than that of earlier messages. The context is passed into the tx() vtable function.

Cost is roughly linear in the number of emitted CAN frames plus log-time queue indexing.
Memory use is one TX transfer object plus one shared TX frame object per emitted CAN frame.

Returns true on success; false on invalid arguments, OOM, TX queue exhaustion, or no available interface.
See err.oom and err.tx_capacity for OOM/capacity failures; a drop because no requested interface is available
increments no counter.

**Native result:** `bool`.

**Call shape [`canard_publish_16b`](../net.lm2#L1645):**

```lm2
net\can\libcanard\canard_publish_16b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:444](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L444) · [canard.h:457](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_publish_16b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L457)


<a id="method-capi_e3ddba7cf40ddc84"></a>
## `canard_refcount_dec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `obj` | `const_canard_bytes_t` | — |

```c
void canard_refcount_dec ( canard_t * const self , const canard_bytes_t obj )
```

Release a TX frame retained earlier. self shall own the underlying tx_frame resource. This is not applicable to RX payload views.

**Native result:** `void`.

**Call shape [`canard_refcount_dec`](../net.lm2#L1477):**

```lm2
net\can\libcanard\canard_refcount_dec(input_self input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:440](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L440) · [canard.h:442](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_refcount_dec](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L442)


<a id="method-capi_e575c723ba17d47c"></a>
## `canard_refcount_inc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `const_canard_bytes_t` | — |

```c
void canard_refcount_inc ( const canard_bytes_t obj )
```

Retain a TX frame view obtained from tx() so it may outlive the callback and the TX queue entry. The retained view must be released before canard_destroy() is invoked on the owning instance. This is not applicable to RX payload views.

**Native result:** `void`.

**Call shape [`canard_refcount_inc`](../net.lm2#L1189):**

```lm2
net\can\libcanard\canard_refcount_inc(input_obj)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:435](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L435) · [canard.h:438](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_refcount_inc](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L438)


<a id="method-capi_f80451e2c334d396"></a>
## `canard_request`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `service_id` | `const_uint16_t` | — |
| `server_node_id` | `const_uint_least8_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Enqueue a service request on all ifaces; other semantics, failure modes, and memory model match canard_publish().

**Native result:** `bool`.

**Call shape [`canard_request`](../net.lm2#L1528):**

```lm2
net\can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:474](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L474) · [canard.h:475](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L475)


<a id="method-capi_ad6fb6be0c2e7b5c"></a>
## `canard_respond`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `service_id` | `const_uint16_t` | — |
| `client_node_id` | `const_uint_least8_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Enqueue a service response on all ifaces; other semantics, failure modes, and memory model match canard_publish().

**Native result:** `bool`.

**Call shape [`canard_respond`](../net.lm2#L1503):**

```lm2
net\can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:484](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L484) · [canard.h:485](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_respond](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L485)


<a id="method-capi_746362f4d7058aec"></a>
## `canard_set_node_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `node_id` | `const_uint_least8_t` | — |

**LMX result type:** `native_bool`.

```c
bool canard_set_node_id ( canard_t * const self , const uint_least8_t node_id )
```

This can be invoked after initialization to manually assign the desired node-ID. This does not disable the occupancy/collision monitoring; the assigned ID will be changed if a collision is found. Started multi-frame TX continuations are canceled and filter reconfiguration is scheduled at next canard_poll(). Anonymous node-ID is not allowed. Zero is fine only if compatibility with legacy protocol is not needed. Returns false if any of the arguments are invalid.

**Native result:** `bool`.

**Call shape [`canard_set_node_id`](../net.lm2#L1713):**

```lm2
net\can\libcanard\canard_set_node_id(input_self input_node_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:404](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L404) · [canard.h:409](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_set_node_id](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L409)


<a id="method-capi_429562ab10d6ee24"></a>
## `canard_subscribe_13b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `subject_id` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `transfer_id_timeout` | `const_canard_us_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_13b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_13b`](../net.lm2#L1358):**

```lm2
net\can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:510](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_subscribe_13b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L510)


<a id="method-capi_9818ddd012a577a6"></a>
## `canard_subscribe_16b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `subject_id` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `transfer_id_timeout` | `const_canard_us_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_16b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Register a new subscription on a subject with 13-bit or 16-bit ID. There may be at most one subscription per subject-ID under each ID size; IDs of different sizes do not collide. The subscription instance must not be moved while in use.

The extent specifies the maximum message size that can be received from the subject; longer messages will be
truncated per the implicit truncation rule (see the Spec).
Subscription updates are log-time; per-remote RX session state is allocated lazily on demand.

Returns the passed subscription on success, the incumbent if there is already a subscription for the same subject,
or NULL if any of the arguments are invalid. Clobbers the passed subscription on failure.

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_16b`](../net.lm2#L1371):**

```lm2
net\can\libcanard\canard_subscribe_16b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:494](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L494) · [canard.h:504](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_subscribe_16b](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L504)


<a id="method-capi_33b0b9606b7943bd"></a>
## `canard_subscribe_request`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `service_id` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `transfer_id_timeout` | `const_canard_us_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Unicast transfers in Cyphal/CAN v1.1 are supposed to be modeled as requests to service-ID 511, with a 128-element array of transfer-ID counters, one per remote. Some large nonzero transfer-ID timeout is required to satisfy the deduplication requirement. This is outside of the scope of this library so it's not implemented here. There may be at most one request subscription per service-ID. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_request`](../net.lm2#L1339):**

```lm2
net\can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:517](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L517) · [canard.h:523](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_subscribe_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L523)


<a id="method-capi_9b821bbc59d88c26"></a>
## `canard_subscribe_response`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `service_id` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

There may be at most one response subscription per service-ID. Response transfers necessarily have a zero transfer-ID timeout: https://github.com/OpenCyphal/libcanard/issues/247. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_subscribe_response`](../net.lm2#L1417):**

```lm2
net\can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:530](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L530) · [canard.h:534](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_subscribe_response](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L534)


<a id="method-capi_273567bd55378b53"></a>
## `canard_unsubscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |

```c
void canard_unsubscribe ( canard_t * const self , canard_subscription_t * const subscription )
```

This can be used to undo all kinds of subscriptions, incl. v0. Complexity is log-time in the subscription set plus linear in the number of remote sessions owned by it.

**Native result:** `void`.

**Call shape [`canard_unsubscribe`](../net.lm2#L1315):**

```lm2
net\can\libcanard\canard_unsubscribe(input_self input_subscription)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:546](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L546) · [canard.h:548](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_unsubscribe](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L548)


<a id="method-capi_15f79afcd27ddaef"></a>
## `canard_v0_crc_seed_from_data_type_signature`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_type_signature` | `const_uint64_t` | — |

**LMX result type:** `uint16_t`.

```c
uint16_t canard_v0_crc_seed_from_data_type_signature ( const uint64_t data_type_signature )
```

Computes the CRC-16/CCITT-FALSE checksum of the data type signature in the little-endian byte order. This value is then used to seed the transfer CRC for UAVCAN v0 and DroneCAN transfers.

**Native result:** `uint16_t`.

**Call shape [`canard_v0_crc_seed_from_data_type_signature`](../net.lm2#L1292):**

```lm2
net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:655](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L655) · [canard.h:657](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_crc_seed_from_data_type_signature](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L657)


<a id="method-capi_27e9f985243c6dff"></a>
## `canard_v0_publish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `iface_bitmap` | `const_uint_least8_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `data_type_id` | `const_uint16_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_v0_publish ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t data_type_id , const uint16_t crc_seed , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

--------------------------------- UAVCAN v0 & DroneCAN legacy compatibility API ---------------------------------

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

**Native result:** `bool`.

**Call shape [`canard_v0_publish`](../net.lm2#L1673):**

```lm2
net\can\libcanard\canard_v0_publish(input_self input_deadline input_iface_bitmap input_priority input_data_type_id input_crc_seed input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:550](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L550) · [canard.h:587](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_publish](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L587)


<a id="method-capi_83b69a62541fde90"></a>
## `canard_v0_request`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `data_type_id` | `const_uint_least8_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `server_node_id` | `const_uint_least8_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_v0_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Enqueue a legacy v0 service request on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

**Native result:** `bool`.

**Call shape [`canard_v0_request`](../net.lm2#L1583):**

```lm2
net\can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:597](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L597) · [canard.h:599](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L599)


<a id="method-capi_c407748969543ebf"></a>
## `canard_v0_respond`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `deadline` | `const_canard_us_t` | — |
| `priority` | `const_canard_prio_t` | — |
| `data_type_id` | `const_uint_least8_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `client_node_id` | `const_uint_least8_t` | — |
| `transfer_id` | `const_uint_least8_t` | — |
| `payload` | `const_canard_bytes_chain_t` | — |
| `user_context` | `void_ptr_const` | — |

**LMX result type:** `native_bool`.

```c
bool canard_v0_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )
```

Enqueue a legacy v0 service response on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

**Native result:** `bool`.

**Call shape [`canard_v0_respond`](../net.lm2#L1556):**

```lm2
net\can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:609](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L609) · [canard.h:611](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_respond](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L611)


<a id="method-capi_e5d59546f2ec7acf"></a>
## `canard_v0_subscribe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `data_type_id` | `const_uint16_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `transfer_id_timeout` | `const_canard_us_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Register a legacy v0 message subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b(). Anonymous v0 messages carry only the 2 low data-type-ID bits, so only data_type_id in [0,3] can receive them.

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe`](../net.lm2#L1396):**

```lm2
net\can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:621](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L621) · [canard.h:625](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_subscribe](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L625)


<a id="method-capi_73faa8fb783953bc"></a>
## `canard_v0_subscribe_request`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `data_type_id` | `const_uint_least8_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `transfer_id_timeout` | `const_canard_us_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )
```

Register a legacy v0 request subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe_request`](../net.lm2#L1441):**

```lm2
net\can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:633](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L633) · [canard.h:636](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_subscribe_request](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L636)


<a id="method-capi_842d7fafd0c42c74"></a>
## `canard_v0_subscribe_response`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `canard_t_ptr_const` | — |
| `subscription` | `canard_subscription_t_ptr_const` | — |
| `data_type_id` | `const_uint_least8_t` | — |
| `crc_seed` | `const_uint16_t` | — |
| `extent` | `const_size_t` | — |
| `vtable` | `const_canard_subscription_vtable_t_ptr_const` | — |

**LMX result type:** `@canard_subscription_t`.

```c
canard_subscription_t * canard_v0_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_subscription_vtable_t * const vtable )
```

Register a legacy v0 response subscription. Response transfers necessarily have a zero transfer-ID timeout. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

**Native result:** `canard_subscription_t *`.

**Call shape [`canard_v0_subscribe_response`](../net.lm2#L1464):**

```lm2
net\can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [canard.h:644](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L644) · [canard.h:648](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [Repository: libcanard: canard_v0_subscribe_response](https://github.com/OpenCyphal/libcanard/blob/f82291298ef19cf2ae1abee75007a5d8fae83801/libcanard/canard.h#L648)
