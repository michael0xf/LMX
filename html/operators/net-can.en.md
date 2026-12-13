# CAN communication

CAN communication — the libcanard library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\can`.

CAN carries short frames identified by numeric IDs. Configure transport and addressing, queue outgoing data and process received frames. Checksums and type identifiers connect frames to the message format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcanard | [Help](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1130) | Cyphal/CAN transport and versioned data-type helpers with explicit subscriptions, transfer lifetimes and allocator hooks. |

## Contents

- [Frames and transmission](#purpose-frames)
- [Filters and addressing](#purpose-filters)
- [Channels and options](#purpose-connection)

<a id="purpose-frames"></a>
## Frames and transmission

Frames enter a transmit queue or receive processing with an identifier and payload bytes.

`self` is the Canard instance. `timestamp` is monotonic reception time in microseconds; `iface_index` selects the interface. `extended_can_id` holds the 29-bit CAN ID, and `can_data` holds the frame payload.

- [`net\can\canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1679)

  True if successfully processed, false if any of the arguments are invalid. Other failures are reported via the counters. This function should not be invoked from the callbacks. Subscription callbacks may run synchronously before this function returns. The lifetime of can_data can end after this function returns. Dominant steady-state cost is log-time subscription/session lookup; RX memory is allocated only when new state is needed, and multi-frame payload ownership is transferred via origin.

  **Call shape [`canard_ingest_frame`](../../docs/core_catalog/bindings/net.lm2#L1679):**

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

  **C implementation:** [canard.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2071)

  Source: [canard.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-422) · [LMX adapter: net.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1661) · [canard.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-429) · [LMX adapter: net.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1661)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_458b5233f44f5823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:429 (libcanard: canard_ingest_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-429) · [LMX adapter: net.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1661)

<a id="purpose-filters"></a>
## Filters and addressing

A filter selects accepted identifiers; addressing associates frames with nodes and message types.

`self` selects a Canard instance; `node_id` sets its local node ID under the selected protocol version’s rules.

- [`net\can\canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1818)

  This can be invoked after initialization to manually assign the desired node-ID. This does not disable the occupancy/collision monitoring; the assigned ID will be changed if a collision is found. Started multi-frame TX continuations are canceled and filter reconfiguration is scheduled at next canard_poll(). Anonymous node-ID is not allowed. Zero is fine only if compatibility with legacy protocol is not needed. Returns false if any of the arguments are invalid.

  **Call shape [`canard_set_node_id`](../../docs/core_catalog/bindings/net.lm2#L1818):**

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

  **C implementation:** [canard.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2010)

  Source: [canard.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-404) · [LMX adapter: net.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1806) · [canard.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-409) · [LMX adapter: net.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1806)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_746362f4d7058aec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:409 (libcanard: canard_set_node_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-409) · [LMX adapter: net.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1806)

<a id="purpose-connection"></a>
## Channels and options

Transport parameters define sizes, identifiers and channel constraints.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`self` is the Canard instance whose resources are released through its configured memory interface.

- [`net\can\canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1237)

  The application MUST destroy all subscriptions before invoking this (this is asserted). The application MUST also release all retained TX frame views before invoking this. The TX queue will be purged automatically if not empty.

  **Call shape [`canard_destroy`](../../docs/core_catalog/bindings/net.lm2#L1237):**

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

  **C implementation:** [canard.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1994)

  Source: [canard.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-399) · [LMX adapter: net.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1229) · [canard.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-402) · [LMX adapter: net.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1229)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_6517eaa0e95eb228).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:402 (libcanard: canard_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-402) · [LMX adapter: net.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1229)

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

- [`net\can\canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1851)

  Returns the installed subscription if found, otherwise NULL. Invalid kind values also return NULL. Complexity is log-time in the subscription set of the requested kind.

  **Call shape [`canard_find_subscription`](../../docs/core_catalog/bindings/net.lm2#L1851):**

  ```lm2
  net\can\libcanard\canard_find_subscription(input_self input_kind input_port_id)
  ```

  **C implementation:** [canard.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1843)

  Source: [canard.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-540) · [LMX adapter: net.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1838) · [canard.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-542) · [LMX adapter: net.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_73fbbec55f05cc4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:542 (libcanard: canard_find_subscription)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-542) · [LMX adapter: net.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1838)

- [`net\can\canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1296)

  Returns a bitmap of interfaces that have pending transmissions. This is useful for IO multiplexing.

  **Call shape [`canard_pending_ifaces`](../../docs/core_catalog/bindings/net.lm2#L1296):**

  ```lm2
  net\can\libcanard\canard_pending_ifaces(input_self)
  ```

  **C implementation:** [canard.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-870)

  Source: [canard.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-419) · [LMX adapter: net.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1289) · [canard.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-420) · [LMX adapter: net.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1289)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_f2b5fba630c4bf1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:420 (libcanard: canard_pending_ifaces)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-420) · [LMX adapter: net.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1289)

- [`net\can\canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1833)

  This must be invoked periodically to ensure liveliness. The function must be called asap once any of the interfaces for which there are pending outgoing transfers become writable, and not less frequently than once in a few milliseconds. The invocation rate defines the resolution of deadline handling. Work is proportional to expired/pending TX work; dirty RX filters may add subscription-dependent one-time cost. This is also where deferred hardware filter reconfiguration is attempted.

  **Call shape [`canard_poll`](../../docs/core_catalog/bindings/net.lm2#L1833):**

  ```lm2
  net\can\libcanard\canard_poll(input_self input_tx_ready_iface_bitmap)
  ```

  **C implementation:** [canard.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2023)

  Source: [canard.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-411) · [LMX adapter: net.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1822) · [canard.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-417) · [LMX adapter: net.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1822)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_0fa886432a59bebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:417 (libcanard: canard_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-417) · [LMX adapter: net.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1822)

- [`net\can\canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1711)

  **Call shape [`canard_publish_13b`](../../docs/core_catalog/bindings/net.lm2#L1711):**

  ```lm2
  net\can\libcanard\canard_publish_13b(input_self input_deadline input_iface_bitmap input_priority input_subject_id input_transfer_id input_payload input_user_context)
  ```

  **C implementation:** [canard.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-916)

  Source: [canard.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-465) · [LMX adapter: net.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1684)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_8a00fee45bf17b3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:465 (libcanard: canard_publish_13b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-465) · [LMX adapter: net.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1684)

- [`net\can\canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1735)

  Enqueue a message transfer on the specified interfaces. Use CANARD_IFACE_BITMAP_ALL to send on all interfaces. The bitmap is ANDed with the node's available interfaces set at init; a transfer targeting no available interface is enqueued nowhere and false is returned. Message ordering observed on the bus is guaranteed per subject as long as the priority of later messages is not higher (numerically not lower) than that of earlier messages. The context is passed into the tx() vtable function.

  **Call shape [`canard_publish_16b`](../../docs/core_catalog/bindings/net.lm2#L1735):**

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

  **C implementation:** [canard.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-881)

  Source: [canard.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-444) · [LMX adapter: net.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1684) · [canard.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-457) · [LMX adapter: net.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1684)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e58831eb81f471a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:457 (libcanard: canard_publish_16b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-457) · [LMX adapter: net.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1684)

- [`net\can\canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1526)

  Release a TX frame retained earlier. self shall own the underlying tx_frame resource. This is not applicable to RX payload views.

  **Call shape [`canard_refcount_dec`](../../docs/core_catalog/bindings/net.lm2#L1526):**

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

  **C implementation:** [canard.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-388)

  Source: [canard.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-440) · [LMX adapter: net.lm2:1517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1517) · [canard.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-442) · [LMX adapter: net.lm2:1517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1517)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e3ddba7cf40ddc84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:442 (libcanard: canard_refcount_dec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-442) · [LMX adapter: net.lm2:1517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1517)

- [`net\can\canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1273)

  Retain a TX frame view obtained from tx() so it may outlive the callback and the TX queue entry. The retained view must be released before canard_destroy() is invoked on the owning instance. This is not applicable to RX payload views.

  **Call shape [`canard_refcount_inc`](../../docs/core_catalog/bindings/net.lm2#L1273):**

  ```lm2
  net\can\libcanard\canard_refcount_inc(input_obj)
  ```

  **C implementation:** [canard.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-379)

  Source: [canard.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-435) · [LMX adapter: net.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1266) · [canard.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-438) · [LMX adapter: net.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1266)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e575c723ba17d47c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:438 (libcanard: canard_refcount_inc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-438) · [LMX adapter: net.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1266)

- [`net\can\canard_request`](../../docs/core_catalog/bindings/net.lm2#L1589)

  Enqueue a service request on all ifaces; other semantics, failure modes, and memory model match canard_publish().

  **Call shape [`canard_request`](../../docs/core_catalog/bindings/net.lm2#L1589):**

  ```lm2
  net\can\libcanard\canard_request(input_self input_deadline input_priority input_service_id input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **C implementation:** [canard.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-960)

  Source: [canard.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-474) · [LMX adapter: net.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1562) · [canard.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-475) · [LMX adapter: net.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1562)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_f80451e2c334d396).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:475 (libcanard: canard_request)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-475) · [LMX adapter: net.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1562)

- [`net\can\canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1558)

  Enqueue a service response on all ifaces; other semantics, failure modes, and memory model match canard_publish().

  **Call shape [`canard_respond`](../../docs/core_catalog/bindings/net.lm2#L1558):**

  ```lm2
  net\can\libcanard\canard_respond(input_self input_deadline input_priority input_service_id input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **C implementation:** [canard.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-973)

  Source: [canard.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-484) · [LMX adapter: net.lm2:1531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1531) · [canard.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-485) · [LMX adapter: net.lm2:1531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1531)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_ad6fb6be0c2e7b5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:485 (libcanard: canard_respond)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-485) · [LMX adapter: net.lm2:1531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1531)

- [`net\can\canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1379)

  **Call shape [`canard_subscribe_13b`](../../docs/core_catalog/bindings/net.lm2#L1379):**

  ```lm2
  net\can\libcanard\canard_subscribe_13b(input_self input_subscription input_subject_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **C implementation:** [canard.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1801)

  Source: [canard.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-510) · [LMX adapter: net.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1358)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_429562ab10d6ee24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:510 (libcanard: canard_subscribe_13b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-510) · [LMX adapter: net.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1358)

- [`net\can\canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1398)

  Register a new subscription on a subject with 13-bit or 16-bit ID. There may be at most one subscription per subject-ID under each ID size; IDs of different sizes do not collide. The subscription instance must not be moved while in use.

  **Call shape [`canard_subscribe_16b`](../../docs/core_catalog/bindings/net.lm2#L1398):**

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

  **C implementation:** [canard.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1790)

  Source: [canard.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-494) · [LMX adapter: net.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1358) · [canard.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-504) · [LMX adapter: net.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1358)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_9818ddd012a577a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:504 (libcanard: canard_subscribe_16b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-504) · [LMX adapter: net.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1358)

- [`net\can\canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1354)

  Unicast transfers in Cyphal/CAN v1.1 are supposed to be modeled as requests to service-ID 511, with a 128-element array of transfer-ID counters, one per remote. Some large nonzero transfer-ID timeout is required to satisfy the deduplication requirement. This is outside of the scope of this library so it's not implemented here. There may be at most one request subscription per service-ID. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Call shape [`canard_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1354):**

  ```lm2
  net\can\libcanard\canard_subscribe_request(input_self input_subscription input_service_id input_extent input_transfer_id_timeout input_vtable)
  ```

  **C implementation:** [canard.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1819)

  Source: [canard.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-517) · [LMX adapter: net.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1329) · [canard.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-523) · [LMX adapter: net.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1329)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_33b0b9606b7943bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:523 (libcanard: canard_subscribe_request)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-523) · [LMX adapter: net.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1329)

- [`net\can\canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1454)

  There may be at most one response subscription per service-ID. Response transfers necessarily have a zero transfer-ID timeout: https://github.com/OpenCyphal/libcanard/issues/247. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Call shape [`canard_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1454):**

  ```lm2
  net\can\libcanard\canard_subscribe_response(input_self input_subscription input_service_id input_extent input_vtable)
  ```

  **C implementation:** [canard.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1832)

  Source: [canard.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-530) · [LMX adapter: net.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1433) · [canard.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-534) · [LMX adapter: net.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1433)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_9b821bbc59d88c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:534 (libcanard: canard_subscribe_response)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-534) · [LMX adapter: net.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1433)

- [`net\can\canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1324)

  This can be used to undo all kinds of subscriptions, incl. v0. Complexity is log-time in the subscription set plus linear in the number of remote sessions owned by it.

  **Call shape [`canard_unsubscribe`](../../docs/core_catalog/bindings/net.lm2#L1324):**

  ```lm2
  net\can\libcanard\canard_unsubscribe(input_self input_subscription)
  ```

  **C implementation:** [canard.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1891)

  Source: [canard.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-546) · [LMX adapter: net.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1314) · [canard.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-548) · [LMX adapter: net.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1314)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_273567bd55378b53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:548 (libcanard: canard_unsubscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-548) · [LMX adapter: net.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1314)

- [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1309)

  Computes the CRC-16/CCITT-FALSE checksum of the data type signature in the little-endian byte order. This value is then used to seed the transfer CRC for UAVCAN v0 and DroneCAN transfers.

  **Call shape [`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/net.lm2#L1309):**

  ```lm2
  net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(input_data_type_signature)
  ```

  **C implementation:** [canard.c:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-2097)

  Source: [canard.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-655) · [LMX adapter: net.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1301) · [canard.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-657) · [LMX adapter: net.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1301)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_15f79afcd27ddaef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:657 (libcanard: canard_v0_crc_seed_from_data_type_signature)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-657) · [LMX adapter: net.lm2:1301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1301)

- [`net\can\canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1770)

  --------------------------------- UAVCAN v0 & DroneCAN legacy compatibility API ---------------------------------

  **Call shape [`canard_v0_publish`](../../docs/core_catalog/bindings/net.lm2#L1770):**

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

  **C implementation:** [canard.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-986)

  Source: [canard.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-550) · [LMX adapter: net.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1740) · [canard.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-587) · [LMX adapter: net.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1740)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_27e9f985243c6dff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:587 (libcanard: canard_v0_publish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-587) · [LMX adapter: net.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1740)

- [`net\can\canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1656)

  Enqueue a legacy v0 service request on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

  **Call shape [`canard_v0_request`](../../docs/core_catalog/bindings/net.lm2#L1656):**

  ```lm2
  net\can\libcanard\canard_v0_request(input_self input_deadline input_priority input_data_type_id input_crc_seed input_server_node_id input_transfer_id input_payload input_user_context)
  ```

  **C implementation:** [canard.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1031)

  Source: [canard.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-597) · [LMX adapter: net.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1627) · [canard.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-599) · [LMX adapter: net.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1627)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_83b69a62541fde90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:599 (libcanard: canard_v0_request)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-599) · [LMX adapter: net.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1627)

- [`net\can\canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1623)

  Enqueue a legacy v0 service response on all interfaces. A nonzero local node-ID and a nonzero destination node-ID are required; other TX semantics match canard_v0_publish().

  **Call shape [`canard_v0_respond`](../../docs/core_catalog/bindings/net.lm2#L1623):**

  ```lm2
  net\can\libcanard\canard_v0_respond(input_self input_deadline input_priority input_data_type_id input_crc_seed input_client_node_id input_transfer_id input_payload input_user_context)
  ```

  **C implementation:** [canard.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1045)

  Source: [canard.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-609) · [LMX adapter: net.lm2:1594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1594) · [canard.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-611) · [LMX adapter: net.lm2:1594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1594)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_c407748969543ebf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:611 (libcanard: canard_v0_respond)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-611) · [LMX adapter: net.lm2:1594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1594)

- [`net\can\canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1428)

  Register a legacy v0 message subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b(). Anonymous v0 messages carry only the 2 low data-type-ID bits, so only data_type_id in [0,3] can receive them.

  **Call shape [`canard_v0_subscribe`](../../docs/core_catalog/bindings/net.lm2#L1428):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **C implementation:** [canard.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1850)

  Source: [canard.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-621) · [LMX adapter: net.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1403) · [canard.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-625) · [LMX adapter: net.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1403)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_e5d59546f2ec7acf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:625 (libcanard: canard_v0_subscribe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-625) · [LMX adapter: net.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1403)

- [`net\can\canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1484)

  Register a legacy v0 request subscription. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Call shape [`canard_v0_subscribe_request`](../../docs/core_catalog/bindings/net.lm2#L1484):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_request(input_self input_subscription input_data_type_id input_crc_seed input_extent input_transfer_id_timeout input_vtable)
  ```

  **C implementation:** [canard.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1862)

  Source: [canard.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-633) · [LMX adapter: net.lm2:1459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1459) · [canard.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-636) · [LMX adapter: net.lm2:1459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1459)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_73faa8fb783953bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:636 (libcanard: canard_v0_subscribe_request)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-636) · [LMX adapter: net.lm2:1459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1459)

- [`net\can\canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1512)

  Register a legacy v0 response subscription. Response transfers necessarily have a zero transfer-ID timeout. Subscription updates are log-time; per-remote RX session state is allocated lazily on demand. Return semantics match canard_subscribe_16b().

  **Call shape [`canard_v0_subscribe_response`](../../docs/core_catalog/bindings/net.lm2#L1512):**

  ```lm2
  net\can\libcanard\canard_v0_subscribe_response(input_self input_subscription input_data_type_id input_crc_seed input_extent input_vtable)
  ```

  **C implementation:** [canard.c:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1880)

  Source: [canard.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-644) · [LMX adapter: net.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1489) · [canard.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-648) · [LMX adapter: net.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1489)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_842d7fafd0c42c74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:648 (libcanard: canard_v0_subscribe_response)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-648) · [LMX adapter: net.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1489)

<a id="example-capi_15f79afcd27ddaef"></a>
#### LMX example · `canard_v0_crc_seed_from_data_type_signature`

In protocol v0 the checksum starts from a value derived from the data type signature. Use a 64-bit all-zero signature.

```lm2
InitialChecksum:
    return: uint16_t
    run:
        const: uint64_t: signature := 0
        return: net\can\libcanard\canard_v0_crc_seed_from_data_type_signature(signature)
```

The result is 12606. It is the starting value for processing the message bytes.

[`canard_v0_crc_seed_from_data_type_signature`](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_15f79afcd27ddaef) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/control_extra_libcanard.help.lm2#L67)

**Practical examples**

- [Serialize a short message into a CAN frame](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#scenario-more_systems_canard_frame)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`kind` is a Canard transfer kind; the result identifies its protocol version.

- [`net\can\canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1284)

  **Call shape [`canard_kind_version`](../../docs/core_catalog/bindings/net.lm2#L1284):**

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

  **Implementation in header:** [canard.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1278)

  Source: [canard.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1278)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_0429dec83766e5b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:107 (libcanard: canard_kind_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-107) · [LMX adapter: net.lm2:1278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1278)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `self`, `vtable`, `memory` | Self is the object to initialize; vtable supplies Canard callbacks, and memory supplies allocation/deallocation interfaces. |
| `iface_bitmap`, `tx_queue_capacity`, `filter_count` | Iface_bitmap selects interfaces; tx_queue_capacity sets transmit-queue capacity, and filter_count is the number of hardware filters available for configuration. |
| `prng_seed` | The internal pseudorandom generator seed. |

- [`net\can\canard_new`](../../docs/core_catalog/bindings/net.lm2#L1801)

  The TX queue is shared between all redundant interfaces with deduplication (each frame is enqueued only once). The capacity set here is therefore the total capacity across all interfaces.

  **Call shape [`canard_new`](../../docs/core_catalog/bindings/net.lm2#L1801):**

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

  **C implementation:** [canard.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.c&lang=en#line-1964)

  Source: [canard.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-363) · [LMX adapter: net.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775) · [canard.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-391) · [LMX adapter: net.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_libcanard.md#method-capi_076a70152a96d111).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyphal](https://en.wikipedia.org/wiki/Cyphal) · [Wikipedia: CAN bus](https://en.wikipedia.org/wiki/CAN_bus) · [C source: canard.h:391 (libcanard: canard_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcanard%2Flibcanard%2Fcanard.h&lang=en#line-391) · [LMX adapter: net.lm2:1775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1775)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_canard_frame.lm3&lang=en&ref=main#line-1)

[All operator groups](../operators.en.md)
