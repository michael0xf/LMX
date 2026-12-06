# bundles_extra:cute_net — method reference

Pinned source version: `1.03`. License: zlib AND ISC AND MIT (zlib selected for cute code; embedded libhydrogen/STROBE notices retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `connect_token` | `const uint8_t *` | Parameter of the source C declaration. |

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

The client will make an attempt to connect to all servers listed in the connect token, one after another. If no server can be connected to the client's state will be set to an error state. Call `cn_client_state_get` to get the client's state. Once `cn_client_connect` is called then successive calls to `cn_client_update` is expected, where `cn_client_update` will perform the connection handshake and make connection attempts to your servers.

**Native result:** `cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_client_connect(client := input_client; connect_token := input_connect_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)


<a id="method-capi_87d759b3f449d254"></a>
## `cn_client_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `port` | `uint16_t` | Parameter of the source C declaration. |
| `application_id` | `uint64_t` | Parameter of the source C declaration. |
| `use_ipv6` | `bool` | Parameter of the source C declaration. |
| `user_allocator_context` | `void *` | Parameter of the source C declaration. |

```c
cn_client_t * cn_client_create ( uint16_t port , uint64_t application_id , bool use_ipv6 , void * user_allocator_context )
```

**Native result:** `cn_client_t *`.

**Call shape:**

```lm2
net\cute_net\cn_client_create(port := input_port; application_id := input_application_id; use_ipv6 := input_use_ipv6; user_allocator_context := input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b56355158bb3c14e"></a>
## `cn_client_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
void cn_client_destroy ( cn_client_t * client )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_client_destroy(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ef42a1202e7ae3b"></a>
## `cn_client_disconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
void cn_client_disconnect ( cn_client_t * client )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_client_disconnect(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_74d57b9c65513642"></a>
## `cn_client_enable_network_simulator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `latency` | `double` | Parameter of the source C declaration. |
| `jitter` | `double` | Parameter of the source C declaration. |
| `drop_chance` | `double` | Parameter of the source C declaration. |
| `duplicate_chance` | `double` | Parameter of the source C declaration. |

```c
void cn_client_enable_network_simulator ( cn_client_t * client , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_client_enable_network_simulator(client := input_client; latency := input_latency; jitter := input_jitter; drop_chance := input_drop_chance; duplicate_chance := input_duplicate_chance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86b66e8032b77b4d"></a>
## `cn_client_free_packet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `packet` | `void *` | Parameter of the source C declaration. |

```c
void cn_client_free_packet ( cn_client_t * client , void * packet )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_client_free_packet(client := input_client; packet := input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b1863732546e743"></a>
## `cn_client_get_incoming_kbps_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
float cn_client_get_incoming_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68112a86a001af33"></a>
## `cn_client_get_outgoing_kbps_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
float cn_client_get_outgoing_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35b2ed3e009c996c"></a>
## `cn_client_get_packet_loss_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
float cn_client_get_packet_loss_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf0e91312d94f8e9"></a>
## `cn_client_get_rtt_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |

```c
float cn_client_get_rtt_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_client_get_rtt_estimate(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `packet` | `void * *` | Parameter of the source C declaration. |
| `size` | `int *` | Parameter of the source C declaration. |
| `was_sent_reliably` | `bool *` | Parameter of the source C declaration. |

```c
bool cn_client_pop_packet ( cn_client_t * client , void * * packet , int * size , bool * was_sent_reliably )
```

Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

**Native result:** `bool`.

**Call shape:**

```lm2
net\cute_net\cn_client_pop_packet(client := input_client; packet := input_packet; size := input_size; was_sent_reliably := input_was_sent_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `packet` | `const void *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `send_reliably` | `bool` | Parameter of the source C declaration. |

```c
cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )
```

Sends a packet to the server. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

`send_reliably` as true means the packet will be sent reliably an in-order relative to other
reliable packets. Under packet loss the packet will continually be sent until an acknowledgement
from the server is received. False means to send a typical UDP packet, with no special mechanisms
regarding packet loss.

Reliable packets are significantly more expensive than unreliable packets, so try to send any data
that can be lost due to packet loss as an unreliable packet. Of course, some packets are required
to be sent, and so reliable is appropriate. As an optimization some kinds of data, such as frequent
transform updates, can be sent unreliably.

Will return an error result if the packet cannot be queued up for some reason. This typically means
you are sending way too much data to the other end and need to slow down.

IMPORTANT NOTE -- If you send reliable packets you _MUST_ be sending packets both to the server
and to the client. Two-way communication is required. If you only send reliable
packets one-way, it will never hear back from the other end whether or not those
packets safely arrived, and you will stall the connection. It's recommended to
constantly send packets back and forth each game tick. Each packet can confirm
32 other packets, so as a rule of thumb make sure you are sending at least one
packet for every 16 received.

**Native result:** `cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_client_send(client := input_client; packet := input_packet; size := input_size; send_reliably := input_send_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `const cn_client_t *` | Parameter of the source C declaration. |

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Native result:** `cn_client_state_t`.

**Call shape:**

```lm2
net\cute_net\cn_client_state_get(client := input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `cn_client_state_t` | Parameter of the source C declaration. |

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
net\cute_net\cn_client_state_string(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `client` | `cn_client_t *` | Parameter of the source C declaration. |
| `dt` | `double` | Parameter of the source C declaration. |
| `current_time` | `uint64_t` | Parameter of the source C declaration. |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

You should call this one per game loop after calling `cn_client_connect`.

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_client_update(client := input_client; dt := input_dt; current_time := input_current_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

### Arguments

The C declaration does not specify an argument prototype.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

Generates a cryptography key in a cryptographically secure way.

**Native result:** `cn_crypto_key_t`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_net.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L287) · [cute_net.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |
| `byte_count` | `int` | Parameter of the source C declaration. |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

Fills a buffer in a cryptographically secure way (i.e. a slow way).

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_crypto_random_bytes(data := input_data; byte_count := input_byte_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L292) · [cute_net.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `public_key` | `cn_crypto_sign_public_t *` | Parameter of the source C declaration. |
| `secret_key` | `cn_crypto_sign_secret_t *` | Parameter of the source C declaration. |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

Generates a cryptographically secure keypair, used for facilitating connect tokens.

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_crypto_sign_keygen(public_key := input_public_key; secret_key := input_secret_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L297) · [cute_net.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300)


<a id="method-capi_250538f5fde876c0"></a>
## `cn_endpoint_equals`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `cn_endpoint_t` | Parameter of the source C declaration. |
| `b` | `cn_endpoint_t` | Parameter of the source C declaration. |

```c
int cn_endpoint_equals ( cn_endpoint_t a , cn_endpoint_t b )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\cute_net\cn_endpoint_equals(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `endpoint` | `cn_endpoint_t *` | Parameter of the source C declaration. |
| `address_and_port_string` | `const char *` | Parameter of the source C declaration. |

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\cute_net\cn_endpoint_init(endpoint := input_endpoint; address_and_port_string := input_address_and_port_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5fe3b37bea1cc0a4"></a>
## `cn_endpoint_to_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `endpoint` | `cn_endpoint_t` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `buffer_size` | `int` | Parameter of the source C declaration. |

```c
void cn_endpoint_to_string ( cn_endpoint_t endpoint , char * buffer , int buffer_size )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_endpoint_to_string(endpoint := input_endpoint; buffer := input_buffer; buffer_size := input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `details` | `const char *` | Parameter of the source C declaration. |

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Native result:** `CN_INLINE cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_error_failure(details := input_details)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L576)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06b89b8b3690784a"></a>
## `cn_error_success`

### Arguments

No arguments.

```c
CN_INLINE cn_result_t cn_error_success ( void )
```

**Native result:** `CN_INLINE cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_error_success()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cute_net.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L577)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `application_id` | `uint64_t` | Parameter of the source C declaration. |
| `creation_timestamp` | `uint64_t` | Parameter of the source C declaration. |
| `client_to_server_key` | `const cn_crypto_key_t *` | Parameter of the source C declaration. |
| `server_to_client_key` | `const cn_crypto_key_t *` | Parameter of the source C declaration. |
| `expiration_timestamp` | `uint64_t` | Parameter of the source C declaration. |
| `handshake_timeout` | `uint32_t` | Parameter of the source C declaration. |
| `address_count` | `int` | Parameter of the source C declaration. |
| `address_list` | `const char * *` | Parameter of the source C declaration. |
| `client_id` | `uint64_t` | Parameter of the source C declaration. |
| `user_data` | `const uint8_t *` | Parameter of the source C declaration. |
| `shared_secret_key` | `const cn_crypto_sign_secret_t *` | Parameter of the source C declaration. |
| `token_ptr_out` | `uint8_t *` | Parameter of the source C declaration. |

```c
cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )
```

Generates a connect token, useable by clients to authenticate and securely connect to a server. You can use this function whenever a validated client wants to join your game servers.

It's recommended to setup a web service specifically for allowing players to authenticate
themselves (login). Once authenticated, the webservice can call this function and hand
the connect token to the client. The client can then read the public section of the
connect token and see the `address_list` of servers to try and connect to. The client then
sends the connect token to one of these servers to start the connection handshake. If the
handshake completes successfully, the client will connect to the server.

The connect token is protected by an AEAD primitive (https://en.wikipedia.org/wiki/Authenticated_encryption),
which means the token cannot be modified or forged as long as the `shared_secret_key` is
not leaked. In the event your secret key is accidentally leaked, you can always roll a
new one and distribute it to your webservice and game servers.

**Native result:** `cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_generate_connect_token(application_id := input_application_id; creation_timestamp := input_creation_timestamp; client_to_server_key := input_client_to_server_key; server_to_client_key := input_server_to_client_key; expiration_timestamp := input_expiration_timestamp; handshake_timeout := input_handshake_timeout; address_count := input_address_count; address_list := input_address_list; client_id := input_client_id; user_data := input_user_data; shared_secret_key := input_shared_secret_key; token_ptr_out := input_token_ptr_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318)


<a id="method-capi_53e1bb4634ea748a"></a>
## `cn_is_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `cn_result_t` | Parameter of the source C declaration. |

```c
CN_INLINE bool cn_is_error ( cn_result_t result )
```

**Native result:** `CN_INLINE bool`.

**Call shape:**

```lm2
net\cute_net\cn_is_error(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L575)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0550ec2dc5571007"></a>
## `cn_server_config_defaults`

### Arguments

No arguments.

```c
CN_INLINE cn_server_config_t cn_server_config_defaults ( void )
```

**Native result:** `CN_INLINE cn_server_config_t`.

**Call shape:**

```lm2
net\cute_net\cn_server_config_defaults()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5afffcee93b17b95"></a>
## `cn_server_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `config` | `cn_server_config_t` | Parameter of the source C declaration. |

```c
cn_server_t * cn_server_create ( cn_server_config_t config )
```

**Native result:** `cn_server_t *`.

**Call shape:**

```lm2
net\cute_net\cn_server_create(config := input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f6a5eb711991e9f"></a>
## `cn_server_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |

```c
void cn_server_destroy ( cn_server_t * server )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_destroy(server := input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43dae543cc2f087d"></a>
## `cn_server_disconnect_client`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |
| `notify_client` | `bool` | Parameter of the source C declaration. |

```c
void cn_server_disconnect_client ( cn_server_t * server , int client_index , bool notify_client )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_disconnect_client(server := input_server; client_index := input_client_index; notify_client := input_notify_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_812d61668d1143ec"></a>
## `cn_server_enable_network_simulator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `latency` | `double` | Parameter of the source C declaration. |
| `jitter` | `double` | Parameter of the source C declaration. |
| `drop_chance` | `double` | Parameter of the source C declaration. |
| `duplicate_chance` | `double` | Parameter of the source C declaration. |

```c
void cn_server_enable_network_simulator ( cn_server_t * server , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_enable_network_simulator(server := input_server; latency := input_latency; jitter := input_jitter; drop_chance := input_drop_chance; duplicate_chance := input_duplicate_chance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3b96de2a6b48baf"></a>
## `cn_server_free_packet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |

```c
void cn_server_free_packet ( cn_server_t * server , int client_index , void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_free_packet(server := input_server; client_index := input_client_index; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b1f695c0e60fe5a"></a>
## `cn_server_get_incoming_kbps_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |

```c
float cn_server_get_incoming_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(server := input_server; client_index := input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33c9fc421c204c25"></a>
## `cn_server_get_outgoing_kbps_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |

```c
float cn_server_get_outgoing_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(server := input_server; client_index := input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bd9073eaade9ba85"></a>
## `cn_server_get_packet_loss_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |

```c
float cn_server_get_packet_loss_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(server := input_server; client_index := input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ff53d56cff5b272"></a>
## `cn_server_get_rtt_estimate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |

```c
float cn_server_get_rtt_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape:**

```lm2
net\cute_net\cn_server_get_rtt_estimate(server := input_server; client_index := input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a777f03aeffb190"></a>
## `cn_server_is_client_connected`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |

```c
bool cn_server_is_client_connected ( cn_server_t * server , int client_index )
```

**Native result:** `bool`.

**Call shape:**

```lm2
net\cute_net\cn_server_is_client_connected(server := input_server; client_index := input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `event` | `cn_server_event_t *` | Parameter of the source C declaration. |

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

Server events notify of when a client connects/disconnects, or has sent a payload packet. You must free the payload packets with `cn_server_free_packet` when done.

**Native result:** `bool`.

**Call shape:**

```lm2
net\cute_net\cn_server_pop_event(server := input_server; event := input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `packet` | `const void *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `client_index` | `int` | Parameter of the source C declaration. |
| `send_reliably` | `bool` | Parameter of the source C declaration. |

```c
cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )
```

Sends a packet to the client. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

`send_reliably` as true means the packet will be sent reliably an in-order relative to other
reliable packets. Under packet loss the packet will continually be sent until an acknowledgement
from the client is received. False means to send a typical UDP packet, with no special mechanisms
regarding packet loss.

Reliable packets are significantly more expensive than unreliable packets, so try to send any data
that can be lost due to packet loss as an unreliable packet. Of course, some packets are required
to be sent, and so reliable is appropriate. As an optimization some kinds of data, such as frequent
transform updates, can be sent unreliably.

Will return an error result if the packet cannot be queued up for some reason. This typically means
you are sending way too much data to the other end and need to slow down.

IMPORTANT NOTE -- If you send reliable packets you _MUST_ be sending packets both to the server
and to the client. Two-way communication is required. If you only send reliable
packets one-way, it will never hear back from the other end whether or not those
packets safely arrived, and you will stall the connection. It's recommended to
constantly send packets back and forth each game tick. Each packet can confirm
32 other packets, so as a rule of thumb make sure you are sending at least one
packet for every 16 received.

**Native result:** `cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_server_send(server := input_server; packet := input_packet; size := input_size; client_index := input_client_index; send_reliably := input_send_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `address_and_port` | `const char *` | Parameter of the source C declaration. |

```c
void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )
```

WARNING -- For test/dev builds only!

If your server runs in the cloud with a public ip (highly recommended) this function is not at all necessary. However,
for testing purposes a lot of developers want to start out with port forwarding on their personal machine. Unfortunately
routers nowadays will likely act as your public IP. The connect token a client uses must use the router's IP address. As
the token is opened up by the server the server will notice it's local IP (something like 192.168.1.3) will not match the
the server's public ip listed in the connect token, causing a disconnect.

Instead you may specify the server to match against it's *local IP*, instead of the public IP. This of course compromises
the entire security design, but it's a great way to get going before learning how to setup a proper dedicated server with
a real public IP address.

For some more info/context you can see the original GitHub issue on this topic: https://github.com/RandyGaul/cute_headers/issues/344

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_set_public_ip(server := input_server; address_and_port := input_address_and_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `address_and_port` | `const char *` | Parameter of the source C declaration. |

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

Starts up the server, ready to receive new client connections.

Please note that not all users will be able to access an ipv6 server address, so it might
be good to also provide a way to connect through ipv4.

**Native result:** `cn_result_t`.

**Call shape:**

```lm2
net\cute_net\cn_server_start(server := input_server; address_and_port := input_address_and_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)


<a id="method-capi_7a97c4baaa8f5669"></a>
## `cn_server_stop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |

```c
void cn_server_stop ( cn_server_t * server )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_stop(server := input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f24880ae276fdf53"></a>
## `cn_server_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `server` | `cn_server_t *` | Parameter of the source C declaration. |
| `dt` | `double` | Parameter of the source C declaration. |
| `current_time` | `uint64_t` | Parameter of the source C declaration. |

```c
void cn_server_update ( cn_server_t * server , double dt , uint64_t current_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\cute_net\cn_server_update(server := input_server; dt := input_dt; current_time := input_current_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
