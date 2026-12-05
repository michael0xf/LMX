# CAN

[All operator groups](../operators.en.md)

Group: `net\can`.

<a id="library-control-extra-libcanard"></a>
## libcanard

Cyphal/CAN transport and versioned data-type helpers with explicit subscriptions, transfer lifetimes and allocator hooks. Pure CRC helpers need no bus or transport instance.

[Library help](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/control_extra_libcanard.lm3) · [Operation catalog](../../docs/core_catalog/catalog/control_extra_libcanard.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/control_extra_libcanard.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\can\canard_destroy`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L402) | `void canard_destroy ( canard_t * const self )` |
| [`net\can\canard_find_subscription`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L542) | `canard_subscription_t * canard_find_subscription ( const canard_t * const self , const canard_kind_t kind , const uint16_t port_id )` |
| [`net\can\canard_ingest_frame`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L429) | `bool canard_ingest_frame ( canard_t * const self , const canard_us_t timestamp , const uint_least8_t iface_index , const uint32_t extended_can_id , const canard_bytes_t can_data )` |
| [`net\can\canard_kind_version`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L107) | `static inline uint_least8_t canard_kind_version ( const canard_kind_t kind )` |
| [`net\can\canard_new`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L391) | `bool canard_new ( canard_t * const self , const canard_vtable_t * const vtable , const canard_mem_set_t memory , const uint_least8_t iface_bitmap , const size_t tx_queue_capacity , const uint64_t prng_seed , const size_t filter_count )` |
| [`net\can\canard_pending_ifaces`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L420) | `uint_least8_t canard_pending_ifaces ( const canard_t * const self )` |
| [`net\can\canard_poll`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L417) | `void canard_poll ( canard_t * const self , const uint_least8_t tx_ready_iface_bitmap )` |
| [`net\can\canard_publish_13b`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L465) | `bool canard_publish_13b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_publish_16b`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L457) | `bool canard_publish_16b ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t subject_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_refcount_dec`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L442) | `void canard_refcount_dec ( canard_t * const self , const canard_bytes_t obj )` |
| [`net\can\canard_refcount_inc`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L438) | `void canard_refcount_inc ( const canard_bytes_t obj )` |
| [`net\can\canard_request`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L475) | `bool canard_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_respond`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L485) | `bool canard_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint16_t service_id , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_set_node_id`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L409) | `bool canard_set_node_id ( canard_t * const self , const uint_least8_t node_id )` |
| [`net\can\canard_subscribe_13b`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L510) | `canard_subscription_t * canard_subscribe_13b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_subscribe_16b`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L504) | `canard_subscription_t * canard_subscribe_16b ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t subject_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_subscribe_request`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L523) | `canard_subscription_t * canard_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_subscribe_response`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L534) | `canard_subscription_t * canard_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t service_id , const size_t extent , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_unsubscribe`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L548) | `void canard_unsubscribe ( canard_t * const self , canard_subscription_t * const subscription )` |
| [`net\can\canard_v0_crc_seed_from_data_type_signature`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L657) | `uint16_t canard_v0_crc_seed_from_data_type_signature ( const uint64_t data_type_signature )` |
| [`net\can\canard_v0_publish`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L587) | `bool canard_v0_publish ( canard_t * const self , const canard_us_t deadline , const uint_least8_t iface_bitmap , const canard_prio_t priority , const uint16_t data_type_id , const uint16_t crc_seed , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_v0_request`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L599) | `bool canard_v0_request ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t server_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_v0_respond`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L611) | `bool canard_v0_respond ( canard_t * const self , const canard_us_t deadline , const canard_prio_t priority , const uint_least8_t data_type_id , const uint16_t crc_seed , const uint_least8_t client_node_id , const uint_least8_t transfer_id , const canard_bytes_chain_t payload , void * const user_context )` |
| [`net\can\canard_v0_subscribe`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L625) | `canard_subscription_t * canard_v0_subscribe ( canard_t * const self , canard_subscription_t * const subscription , const uint16_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_v0_subscribe_request`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L636) | `canard_subscription_t * canard_v0_subscribe_request ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_us_t transfer_id_timeout , const canard_subscription_vtable_t * const vtable )` |
| [`net\can\canard_v0_subscribe_response`](../../third_party/lmx_c99_compact/vendor/libcanard/libcanard/canard.h#L648) | `canard_subscription_t * canard_v0_subscribe_response ( canard_t * const self , canard_subscription_t * const subscription , const uint_least8_t data_type_id , const uint16_t crc_seed , const size_t extent , const canard_subscription_vtable_t * const vtable )` |

[All operator groups](../operators.en.md)
