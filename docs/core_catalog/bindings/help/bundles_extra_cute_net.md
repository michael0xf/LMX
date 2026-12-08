# bundles_extra:cute_net — method reference

Pinned source version: `1.03`. License: zlib AND ISC AND MIT (zlib selected for cute code; embedded libhydrogen/STROBE notices retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `connect_token` | `const_uint8_t_ptr` | Encoded connection token containing the authorized server endpoints, expiry and cryptographic connection data. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

The client will make an attempt to connect to all servers listed in the connect token, one after another. If no server can be connected to the client's state will be set to an error state. Call `cn_client_state_get` to get the client's state. Once `cn_client_connect` is called then successive calls to `cn_client_update` is expected, where `cn_client_update` will perform the connection handshake and make connection attempts to your servers.

**Native result:** `cn_result_t`.

**Call shape [`cn_client_connect`](../net.lm2#L3825):**

```lm2
net\cute_net\cn_client_connect(input_client input_connect_token)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:8988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8988)

Source: [cute_net.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L350) · [cute_net.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L357)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_87d759b3f449d254"></a>
## `cn_client_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `port` | `uint16_t` | Port for opening a UDP socket. |
| `application_id` | `uint64_t` | A unique number to identify your game, can be whatever value you like. This must be the same number as in `cn_server_create`. |
| `use_ipv6` | `native_bool` | Whether or not the socket should turn on ipv6. Some users will not have ipv6 enabled, so this defaults to false. |
| `user_allocator_context` | `@` | Used for custom allocators, this can be set to NULL. |

**LMX result type:** `@cn_client_t`.

```c
cn_client_t * cn_client_create ( uint16_t port , uint64_t application_id , bool use_ipv6 , void * user_allocator_context )
```

**Native result:** `cn_client_t *`.

**Call shape [`cn_client_create`](../net.lm2#L4100):**

```lm2
net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:8957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8957)

Source: [cute_net.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L340) · [cute_net.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L342) · [cute_net.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L341) · [cute_net.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L344) · [cute_net.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b56355158bb3c14e"></a>
## `cn_client_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

```c
void cn_client_destroy ( cn_client_t * client )
```

**Native result:** `void`.

**Call shape [`cn_client_destroy`](../net.lm2#L4192):**

```lm2
net\cute_net\cn_client_destroy(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:8979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8979)

Source: [cute_net.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L348)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4ef42a1202e7ae3b"></a>
## `cn_client_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

```c
void cn_client_disconnect ( cn_client_t * client )
```

**Native result:** `void`.

**Call shape [`cn_client_disconnect`](../net.lm2#L4197):**

```lm2
net\cute_net\cn_client_disconnect(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8993)

Source: [cute_net.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_74d57b9c65513642"></a>
## `cn_client_enable_network_simulator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `latency` | `double` | Base simulated packet-delivery delay in seconds. † |
| `jitter` | `double` | Range of additional nonnegative random delivery delay in seconds. † |
| `drop_chance` | `double` | Probability from zero to one of discarding a simulated outgoing packet. † |
| `duplicate_chance` | `double` | Probability from zero to one of retaining a delivered packet for a simulated duplicate delivery. † |

```c
void cn_client_enable_network_simulator ( cn_client_t * client , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Call shape [`cn_client_enable_network_simulator`](../net.lm2#L3860):**

```lm2
net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9069)

Source: [cute_net.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L415)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_86b66e8032b77b4d"></a>
## `cn_client_free_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `packet` | `@` | Received packet buffer previously returned by cn_client_pop_packet, now ready to release. † |

```c
void cn_client_free_packet ( cn_client_t * client , void * packet )
```

**Native result:** `void`.

**Call shape [`cn_client_free_packet`](../net.lm2#L3885):**

```lm2
net\cute_net\cn_client_free_packet(input_client input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9030)

Source: [cute_net.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L370)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b1863732546e743"></a>
## `cn_client_get_incoming_kbps_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `float`.

```c
float cn_client_get_incoming_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape [`cn_client_get_incoming_kbps_estimate`](../net.lm2#L4169):**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9084)

Source: [cute_net.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_68112a86a001af33"></a>
## `cn_client_get_outgoing_kbps_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `float`.

```c
float cn_client_get_outgoing_kbps_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape [`cn_client_get_outgoing_kbps_estimate`](../net.lm2#L4174):**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9089)

Source: [cute_net.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L419)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_35b2ed3e009c996c"></a>
## `cn_client_get_packet_loss_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `float`.

```c
float cn_client_get_packet_loss_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape [`cn_client_get_packet_loss_estimate`](../net.lm2#L4179):**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9074)

Source: [cute_net.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L416)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cf0e91312d94f8e9"></a>
## `cn_client_get_rtt_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `float`.

```c
float cn_client_get_rtt_estimate ( cn_client_t * client )
```

**Native result:** `float`.

**Call shape [`cn_client_get_rtt_estimate`](../net.lm2#L4184):**

```lm2
net\cute_net\cn_client_get_rtt_estimate(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9079)

Source: [cute_net.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `packet` | `@@` | Receives a received packet buffer, to be released with cn_client_free_packet after use. † |
| `size` | `@int` | Receives the received packet payload size in bytes. † |
| `was_sent_reliably` | `@native_bool` | Optional output indicating whether the packet used reliable, ordered delivery. † |

**LMX result type:** `native_bool`.

```c
bool cn_client_pop_packet ( cn_client_t * client , void * * packet , int * size , bool * was_sent_reliably )
```

Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

**Native result:** `bool`.

**Call shape [`cn_client_pop_packet`](../net.lm2#L3903):**

```lm2
net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9015)

Source: [cute_net.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L365) · [cute_net.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L369)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `packet` | `const_void_ptr` | Application payload bytes to queue for transmission to the peer. † |
| `size` | `int` | Number of application payload bytes to transmit. † |
| `send_reliably` | `native_bool` | True requests acknowledged, retried and ordered delivery; false requests ordinary unreliable delivery. † |

**LMX result type:** `cn_result_t`.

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

**Call shape [`cn_client_send`](../net.lm2#L3843):**

```lm2
net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9035)

Source: [cute_net.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L372) · [cute_net.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@const_cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `cn_client_state_t`.

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Native result:** `cn_client_state_t`.

**Call shape [`cn_client_state_get`](../net.lm2#L4221):**

```lm2
net\cute_net\cn_client_state_get(input_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9046)

Source: [cute_net.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L413)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `cn_client_state_t` | Client connection or error state whose readable name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Native result:** `const char *`.

**Call shape [`cn_client_state_string`](../net.lm2#L3622):**

```lm2
net\cute_net\cn_client_state_string(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9051)

Source: [cute_net.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L414)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `dt` | `double` | Elapsed time in seconds since the previous update, used to advance retries, timeouts and simulated delivery. † |
| `current_time` | `uint64_t` | Current Unix timestamp in seconds, used to check connection-token expiry. † |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

You should call this one per game loop after calling `cn_client_connect`.

**Native result:** `void`.

**Call shape [`cn_client_update`](../net.lm2#L3874):**

```lm2
net\cute_net\cn_client_update(input_client input_dt input_current_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:8998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8998)

Source: [cute_net.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L360) · [cute_net.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cn_crypto_key_t`.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

Generates a cryptography key in a cryptographically secure way.

**Native result:** `cn_crypto_key_t`.

**Call form `cn_crypto_generate_key`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_net.h:5388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5388)

Source: [cute_net.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L287) · [cute_net.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L290)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Destination buffer for cryptographically generated random bytes. † |
| `byte_count` | `int` | Amount of data measured in bytes. † |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

Fills a buffer in a cryptographically secure way (i.e. a slow way).

**Native result:** `void`.

**Call shape [`cn_crypto_random_bytes`](../net.lm2#L3809):**

```lm2
net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:5396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5396)

Source: [cute_net.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L292) · [cute_net.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L295)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `public_key` | `@cn_crypto_sign_public_t` | Receives the public verification key of the generated signing-key pair. † |
| `secret_key` | `@cn_crypto_sign_secret_t` | Receives the secret signing key of the generated key pair. † |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

Generates a cryptographically secure keypair, used for facilitating connect tokens.

**Native result:** `void`.

**Call shape [`cn_crypto_sign_keygen`](../net.lm2#L3915):**

```lm2
net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:5402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5402)

Source: [cute_net.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L297) · [cute_net.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_250538f5fde876c0"></a>
## `cn_endpoint_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `cn_endpoint_t` | One of the two network endpoints, including IP address and port, being compared. † |
| `b` | `cn_endpoint_t` | One of the two network endpoints, including IP address and port, being compared. † |

**LMX result type:** `int`.

```c
int cn_endpoint_equals ( cn_endpoint_t a , cn_endpoint_t b )
```

**Native result:** `int`.

**Call shape [`cn_endpoint_equals`](../net.lm2#L3684):**

```lm2
net\cute_net\cn_endpoint_equals(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:4898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4898)

Source: [cute_net.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L279)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `endpoint` | `@cn_endpoint_t` | Destination endpoint structure receiving the parsed IP address and port. † |
| `address_and_port_string` | `const_char_ptr` | Text representation of the IP address and port to parse. † |

**LMX result type:** `int`.

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Native result:** `int`.

**Call shape [`cn_endpoint_init`](../net.lm2#L3927):**

```lm2
net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4817)

Source: [cute_net.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L277)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5fe3b37bea1cc0a4"></a>
## `cn_endpoint_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `endpoint` | `cn_endpoint_t` | Network endpoint whose IP address and port are formatted as text. † |
| `buffer` | `@char` | Destination buffer for the formatted address and port. † |
| `buffer_size` | `int` | Length or extent of the data referenced by `buffer`. † |

```c
void cn_endpoint_to_string ( cn_endpoint_t endpoint , char * buffer , int buffer_size )
```

**Native result:** `void`.

**Call shape [`cn_endpoint_to_string`](../net.lm2#L3797):**

```lm2
net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:4858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4858)

Source: [cute_net.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L278)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `details` | `const_char_ptr` | Human-readable explanation attached to the failure result. † |

**LMX result type:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Native result:** `CN_INLINE cn_result_t`.

**Call shape [`cn_error_failure`](../net.lm2#L3754):**

```lm2
net\cute_net\cn_error_failure(input_details)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-576)

Source: [cute_net.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_06b89b8b3690784a"></a>
## `cn_error_success`

### Arguments

No arguments.

**LMX result type:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_success ( void )
```

**Native result:** `CN_INLINE cn_result_t`.

**Call shape [`cn_error_success`](../net.lm2#L4151):**

```lm2
net\cute_net\cn_error_success()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-577)

Source: [cute_net.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L577)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `application_id` | `uint64_t` | A unique number to identify your game, can be whatever value you like. This must be the same number as in `cn_client_create` and `cn_server_create`. |
| `creation_timestamp` | `uint64_t` | A unix timestamp of the current time. |
| `client_to_server_key` | `@const_cn_crypto_key_t` | A unique key for this connect token for the client to encrypt packets, and server to decrypt packets. This can be generated with `cn_crypto_generate_key` on your web service. |
| `server_to_client_key` | `@const_cn_crypto_key_t` | A unique key for this connect token for the server to encrypt packets, and the client to decrypt packets. This can be generated with `cn_crypto_generate_key` on your web service. |
| `expiration_timestamp` | `uint64_t` | A unix timestamp for when this connect token expires and becomes invalid. |
| `handshake_timeout` | `uint32_t` | The number of seconds the connection will stay alive during the handshake process before the client and server reject the handshake process as failed. |
| `address_count` | `int` | Must be from 1 to 32 (inclusive). The number of addresses in `address_list`. |
| `address_list` | `const_char_ptr_ptr` | A list of game servers the client can try connecting to, of length `address_count`. |
| `client_id` | `uint64_t` | The unique client identifier. |
| `user_data` | `const_uint8_t_ptr` | Optional buffer of data of `CN_CONNECT_TOKEN_USER_DATA_SIZE` (256) bytes. Can be NULL. |
| `shared_secret_key` | `@const_cn_crypto_sign_secret_t` | Only your webservice and game servers know this key. |
| `token_ptr_out` | `@uint8_t` | Pointer to your buffer, should be `CN_CONNECT_TOKEN_SIZE` bytes large. |

**LMX result type:** `cn_result_t`.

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

**Call shape [`cn_generate_connect_token`](../net.lm2#L4142):**

```lm2
net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:5570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5570)

Source: [cute_net.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L302) · [cute_net.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L318) · [cute_net.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L329) · [cute_net.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L330) · [cute_net.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L319) · [cute_net.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L331) · [cute_net.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L322) · [cute_net.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L321) · [cute_net.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L326) · [cute_net.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L327) · [cute_net.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L324) · [cute_net.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L333) · [cute_net.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L334) · [cute_net.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_53e1bb4634ea748a"></a>
## `cn_is_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `cn_result_t` | Operation result inspected for its success or failure status. † |

**LMX result type:** `native_bool`.

```c
CN_INLINE bool cn_is_error ( cn_result_t result )
```

**Native result:** `CN_INLINE bool`.

**Call shape [`cn_is_error`](../net.lm2#L3704):**

```lm2
net\cute_net\cn_is_error(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-575)

Source: [cute_net.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0550ec2dc5571007"></a>
## `cn_server_config_defaults`

### Arguments

No arguments.

**LMX result type:** `cn_server_config_t`.

```c
CN_INLINE cn_server_config_t cn_server_config_defaults ( void )
```

**Native result:** `CN_INLINE cn_server_config_t`.

**Call shape [`cn_server_config_defaults`](../net.lm2#L4159):**

```lm2
net\cute_net\cn_server_config_defaults()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446)

Source: [cute_net.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L446)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5afffcee93b17b95"></a>
## `cn_server_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `cn_server_config_t` | Server configuration containing application identity, signing keys, capacity, timeouts and allocator settings. † |

**LMX result type:** `@cn_server_t`.

```c
cn_server_t * cn_server_create ( cn_server_config_t config )
```

**Native result:** `cn_server_t *`.

**Call shape [`cn_server_create`](../net.lm2#L3724):**

```lm2
net\cute_net\cn_server_create(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9118)

Source: [cute_net.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L457)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8f6a5eb711991e9f"></a>
## `cn_server_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |

```c
void cn_server_destroy ( cn_server_t * server )
```

**Native result:** `void`.

**Call shape [`cn_server_destroy`](../net.lm2#L4206):**

```lm2
net\cute_net\cn_server_destroy(input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9133)

Source: [cute_net.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L458)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_43dae543cc2f087d"></a>
## `cn_server_disconnect_client`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |
| `notify_client` | `native_bool` | True requests sending a disconnect notification to the client. † |

```c
void cn_server_disconnect_client ( cn_server_t * server , int client_index , bool notify_client )
```

**Native result:** `void`.

**Call shape [`cn_server_disconnect_client`](../net.lm2#L4055):**

```lm2
net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9283)

Source: [cute_net.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_812d61668d1143ec"></a>
## `cn_server_enable_network_simulator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `latency` | `double` | Base simulated packet-delivery delay in seconds. † |
| `jitter` | `double` | Range of additional nonnegative random delivery delay in seconds. † |
| `drop_chance` | `double` | Probability from zero to one of discarding a simulated outgoing packet. † |
| `duplicate_chance` | `double` | Probability from zero to one of retaining a delivered packet for a simulated duplicate delivery. † |

```c
void cn_server_enable_network_simulator ( cn_server_t * server , double latency , double jitter , double drop_chance , double duplicate_chance )
```

**Native result:** `void`.

**Call shape [`cn_server_enable_network_simulator`](../net.lm2#L3988):**

```lm2
net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9311)

Source: [cute_net.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L557)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a3b96de2a6b48baf"></a>
## `cn_server_free_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |
| `data` | `@` | Received event payload buffer to release after the application finishes using it. † |

```c
void cn_server_free_packet ( cn_server_t * server , int client_index , void * data )
```

**Native result:** `void`.

**Call shape [`cn_server_free_packet`](../net.lm2#L4068):**

```lm2
net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9276)

Source: [cute_net.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L507)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b1f695c0e60fe5a"></a>
## `cn_server_get_incoming_kbps_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |

**LMX result type:** `float`.

```c
float cn_server_get_incoming_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape [`cn_server_get_incoming_kbps_estimate`](../net.lm2#L4013):**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9328)

Source: [cute_net.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L560)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_33c9fc421c204c25"></a>
## `cn_server_get_outgoing_kbps_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |

**LMX result type:** `float`.

```c
float cn_server_get_outgoing_kbps_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape [`cn_server_get_outgoing_kbps_estimate`](../net.lm2#L4019):**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9334)

Source: [cute_net.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L561)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bd9073eaade9ba85"></a>
## `cn_server_get_packet_loss_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |

**LMX result type:** `float`.

```c
float cn_server_get_packet_loss_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape [`cn_server_get_packet_loss_estimate`](../net.lm2#L4025):**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9316)

Source: [cute_net.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L558)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5ff53d56cff5b272"></a>
## `cn_server_get_rtt_estimate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |

**LMX result type:** `float`.

```c
float cn_server_get_rtt_estimate ( cn_server_t * server , int client_index )
```

**Native result:** `float`.

**Call shape [`cn_server_get_rtt_estimate`](../net.lm2#L4031):**

```lm2
net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9322)

Source: [cute_net.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L559)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a777f03aeffb190"></a>
## `cn_server_is_client_connected`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |

**LMX result type:** `native_bool`.

```c
bool cn_server_is_client_connected ( cn_server_t * server , int client_index )
```

**Native result:** `bool`.

**Call shape [`cn_server_is_client_connected`](../net.lm2#L4042):**

```lm2
net\cute_net\cn_server_is_client_connected(input_server input_client_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9300)

Source: [cute_net.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `event` | `@cn_server_event_t` | Receives the next connection, disconnection or packet event, including its client and event-specific data. † |

**LMX result type:** `native_bool`.

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

Server events notify of when a client connects/disconnects, or has sent a payload packet. You must free the payload packets with `cn_server_free_packet` when done.

**Native result:** `bool`.

**Call shape [`cn_server_pop_event`](../net.lm2#L4082):**

```lm2
net\cute_net\cn_server_pop_event(input_server input_event)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9271)

Source: [cute_net.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L502) · [cute_net.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L506)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `packet` | `const_void_ptr` | Application payload bytes to queue for transmission to the peer. † |
| `size` | `int` | Number of application payload bytes to transmit. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |
| `send_reliably` | `native_bool` | True requests acknowledged, retried and ordered delivery; false requests ordinary unreliable delivery. † |

**LMX result type:** `cn_result_t`.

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

**Call shape [`cn_server_send`](../net.lm2#L3971):**

```lm2
net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9290)

Source: [cute_net.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L512) · [cute_net.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `address_and_port` | `const_char_ptr` | Public address and port advertised for clients to reach this server. † |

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

**Call shape [`cn_server_set_public_ip`](../net.lm2#L3951):**

```lm2
net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9305)

Source: [cute_net.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L540) · [cute_net.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L555)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `address_and_port` | `const_char_ptr` | Local address and port on which the server binds its UDP socket. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

Starts up the server, ready to receive new client connections.

Please note that not all users will be able to access an ipv6 server address, so it might
be good to also provide a way to connect through ipv4.

**Native result:** `cn_result_t`.

**Call shape [`cn_server_start`](../net.lm2#L3940):**

```lm2
net\cute_net\cn_server_start(input_server input_address_and_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9143)

Source: [cute_net.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L460) · [cute_net.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7a97c4baaa8f5669"></a>
## `cn_server_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |

```c
void cn_server_stop ( cn_server_t * server )
```

**Native result:** `void`.

**Call shape [`cn_server_stop`](../net.lm2#L4211):**

```lm2
net\cute_net\cn_server_stop(input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9160)

Source: [cute_net.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f24880ae276fdf53"></a>
## `cn_server_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `dt` | `double` | Elapsed time in seconds since the previous update, used to advance retries, timeouts and simulated delivery. † |
| `current_time` | `uint64_t` | Current Unix timestamp in seconds, used to check connection-token expiry. † |

```c
void cn_server_update ( cn_server_t * server , double dt , uint64_t current_time )
```

**Native result:** `void`.

**Call shape [`cn_server_update`](../net.lm2#L4001):**

```lm2
net\cute_net\cn_server_update(input_server input_dt input_current_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_net.h:9188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9188)

Source: [cute_net.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_net.h#L509)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)
