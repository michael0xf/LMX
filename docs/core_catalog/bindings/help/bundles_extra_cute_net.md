# bundles_extra:cute_net — method reference

Pinned source version: `1.03`. License: zlib AND ISC AND MIT (zlib selected for cute code; embedded libhydrogen/STROBE notices retained).

<a id="example"></a>
## LMX example · `cn_endpoint_equals`

Two records hold IPv4 address `127.0.0.1` and port 4000. Do they identify the same endpoint?

```lm2
SameEndpoint:
    net\cute_net\cn_endpoint_t: original
    net\cute_net\cn_endpoint_t: copyOfEndpoint
    return: int
    run:
        return: net\cute_net\cn_endpoint_equals(original copyOfEndpoint)
```

The result 1 confirms that both address and port match. The comparison requires no connection.

[`cn_endpoint_equals`](#method-capi_250538f5fde876c0)

## Practical examples

- [Parse a node address and compare endpoints](#scenario-more_systems_cute_endpoint)

## Function examples

[`cn_crypto_random_bytes`](#worked-capi_289e8abe792de50c) · [`cn_server_is_client_connected`](#worked-capi_8a777f03aeffb190) · [`cn_server_pop_event`](#worked-capi_8d16859e2d296079)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a0bedad9aeabdc21"></a>
## `cn_client_connect`

The client will make an attempt to connect to all servers listed in the connect token, one after another. If no server can be connected to the client's state will be set to an error state. Call `cn_client_state_get` to get the client's state. Once `cn_client_connect` is called then successive calls to `cn_client_update` is expected, where `cn_client_update` will perform the connection handshake and make connection attempts to your servers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `connect_token` | `const: @uint8_t` | Encoded connection token containing the authorized server endpoints, expiry and cryptographic connection data. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_client_connect ( cn_client_t * client , const uint8_t * connect_token )
```

**Native result:** `cn_result_t`.

**Call shape [`cn_client_connect`](../net.lm2#L3856):**

```lm2
net\cute_net\cn_client_connect(input_client input_connect_token)
```

**Implementation in header:** [cute_net.h:8988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8988) · [LMX adapter: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3843)

Source: [cute_net.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-350) · [LMX adapter: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3843) · [cute_net.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-357) · [LMX adapter: net.lm2:3843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3843)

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

**Call shape [`cn_client_create`](../net.lm2#L4144):**

```lm2
net\cute_net\cn_client_create(input_port input_application_id input_use_ipv6 input_user_allocator_context)
```

**Implementation in header:** [cute_net.h:8957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8957) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131)

Source: [cute_net.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-340) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131) · [cute_net.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-342) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131) · [cute_net.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-341) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131) · [cute_net.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-344) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131) · [cute_net.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-346) · [LMX adapter: net.lm2:4131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4131)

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

**Call shape [`cn_client_destroy`](../net.lm2#L4241):**

```lm2
net\cute_net\cn_client_destroy(input_client)
```

**Implementation in header:** [cute_net.h:8979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8979) · [LMX adapter: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4236)

Source: [cute_net.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-348) · [LMX adapter: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4236)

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

**Call shape [`cn_client_disconnect`](../net.lm2#L4247):**

```lm2
net\cute_net\cn_client_disconnect(input_client)
```

**Implementation in header:** [cute_net.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8993) · [LMX adapter: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4236)

Source: [cute_net.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-358) · [LMX adapter: net.lm2:4236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4236)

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

**Call shape [`cn_client_enable_network_simulator`](../net.lm2#L3895):**

```lm2
net\cute_net\cn_client_enable_network_simulator(input_client input_latency input_jitter input_drop_chance input_duplicate_chance)
```

**Implementation in header:** [cute_net.h:9069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9069) · [LMX adapter: net.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3881)

Source: [cute_net.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-415) · [LMX adapter: net.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3881)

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

**Call shape [`cn_client_free_packet`](../net.lm2#L3923):**

```lm2
net\cute_net\cn_client_free_packet(input_client input_packet)
```

**Implementation in header:** [cute_net.h:9030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9030) · [LMX adapter: net.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3916)

Source: [cute_net.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-370) · [LMX adapter: net.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3916)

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

**Call shape [`cn_client_get_incoming_kbps_estimate`](../net.lm2#L4214):**

```lm2
net\cute_net\cn_client_get_incoming_kbps_estimate(input_client)
```

**Implementation in header:** [cute_net.h:9084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9084) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

Source: [cute_net.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-418) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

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

**Call shape [`cn_client_get_outgoing_kbps_estimate`](../net.lm2#L4220):**

```lm2
net\cute_net\cn_client_get_outgoing_kbps_estimate(input_client)
```

**Implementation in header:** [cute_net.h:9089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9089) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

Source: [cute_net.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-419) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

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

**Call shape [`cn_client_get_packet_loss_estimate`](../net.lm2#L4226):**

```lm2
net\cute_net\cn_client_get_packet_loss_estimate(input_client)
```

**Implementation in header:** [cute_net.h:9074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9074) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

Source: [cute_net.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-416) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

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

**Call shape [`cn_client_get_rtt_estimate`](../net.lm2#L4232):**

```lm2
net\cute_net\cn_client_get_rtt_estimate(input_client)
```

**Implementation in header:** [cute_net.h:9079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9079) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

Source: [cute_net.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-417) · [LMX adapter: net.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_15e1535b21b03be7"></a>
## `cn_client_pop_packet`

Returns a packet from the server if one is available. You must free this packet when you're done by calling `cn_client_free_packet`.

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

**Native result:** `bool`.

**Call shape [`cn_client_pop_packet`](../net.lm2#L3942):**

```lm2
net\cute_net\cn_client_pop_packet(input_client input_packet input_size input_was_sent_reliably)
```

**Implementation in header:** [cute_net.h:9015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9015) · [LMX adapter: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928)

Source: [cute_net.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-365) · [LMX adapter: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928) · [cute_net.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-369) · [LMX adapter: net.lm2:3928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3928)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_afdd0f2a9111ebd6"></a>
## `cn_client_send`

Sends a packet to the server. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `packet` | `const: @` | Application payload bytes to queue for transmission to the peer. † |
| `size` | `int` | Number of application payload bytes to transmit. † |
| `send_reliably` | `native_bool` | True requests acknowledged, retried and ordered delivery; false requests ordinary unreliable delivery. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_client_send ( cn_client_t * client , const void * packet , int size , bool send_reliably )
```

**Native result:** `cn_result_t`.

**Call shape [`cn_client_send`](../net.lm2#L3876):**

```lm2
net\cute_net\cn_client_send(input_client input_packet input_size input_send_reliably)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [cute_net.h:9035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9035) · [LMX adapter: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3861)

Source: [cute_net.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-372) · [LMX adapter: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3861) · [cute_net.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-397) · [LMX adapter: net.lm2:3861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7198be6c17b22e60"></a>
## `cn_client_state_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `const: @cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |

**LMX result type:** `cn_client_state_t`.

```c
cn_client_state_t cn_client_state_get ( const cn_client_t * client )
```

**Native result:** `cn_client_state_t`.

**Call shape [`cn_client_state_get`](../net.lm2#L4272):**

```lm2
net\cute_net\cn_client_state_get(input_client)
```

**Implementation in header:** [cute_net.h:9046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9046) · [LMX adapter: net.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4266)

Source: [cute_net.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-413) · [LMX adapter: net.lm2:4266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4266)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e9cea56344ef5cc6"></a>
## `cn_client_state_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `cn_client_state_t` | Client connection or error state whose readable name is requested. † |

**LMX result type:** `const: @char`.

```c
const char * cn_client_state_string ( cn_client_state_t state )
```

**Native result:** `const char *`.

**Call shape [`cn_client_state_string`](../net.lm2#L3680):**

```lm2
net\cute_net\cn_client_state_string(input_state)
```

**Implementation in header:** [cute_net.h:9051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9051) · [LMX adapter: net.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3675)

Source: [cute_net.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-414) · [LMX adapter: net.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3675)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d0044db4a141c00b"></a>
## `cn_client_update`

You should call this one per game loop after calling `cn_client_connect`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `client` | `@cn_client_t` | Client connection state holding its UDP transport, authentication token and packet queues. † |
| `dt` | `double` | Elapsed time in seconds since the previous update, used to advance retries, timeouts and simulated delivery. † |
| `current_time` | `uint64_t` | Current Unix timestamp in seconds, used to check connection-token expiry. † |

```c
void cn_client_update ( cn_client_t * client , double dt , uint64_t current_time )
```

**Native result:** `void`.

**Call shape [`cn_client_update`](../net.lm2#L3911):**

```lm2
net\cute_net\cn_client_update(input_client input_dt input_current_time)
```

**Implementation in header:** [cute_net.h:8998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-8998) · [LMX adapter: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3900)

Source: [cute_net.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-360) · [LMX adapter: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3900) · [cute_net.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-363) · [LMX adapter: net.lm2:3900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3900)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fcfea6b32cc1ad85"></a>
## `cn_crypto_generate_key`

Generates a cryptography key in a cryptographically secure way.

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cn_crypto_key_t`.

```c
cn_crypto_key_t cn_crypto_generate_key ( )
```

**Native result:** `cn_crypto_key_t`.

**Call form `cn_crypto_generate_key`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_net.h:5388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5388) · [LMX description: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180)

Source: [cute_net.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-287) · [LMX description: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180) · [cute_net.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-290) · [LMX description: bundles_extra_cute_net.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_net.lmx&lang=en#line-180)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_289e8abe792de50c"></a>
## `cn_crypto_random_bytes`

Fills a buffer in a cryptographically secure way (i.e. a slow way).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Destination buffer for cryptographically generated random bytes. † |
| `byte_count` | `int` | Amount of data measured in bytes. † |

```c
void cn_crypto_random_bytes ( void * data , int byte_count )
```

**Native result:** `void`.

**Call shape [`cn_crypto_random_bytes`](../net.lm2#L3838):**

```lm2
net\cute_net\cn_crypto_random_bytes(input_data input_byte_count)
```

<a id="worked-capi_289e8abe792de50c"></a>
**LMX example · `cn_crypto_random_bytes`**

Count calls to `cn_crypto_random_bytes` while processing the next item.

```lm2
if: hasItem
    net\cute_net\cn_crypto_random_bytes(data byte_count)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [cute_net.h:5396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5396) · [LMX adapter: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831)

Source: [cute_net.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-292) · [LMX adapter: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831) · [cute_net.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-295) · [LMX adapter: net.lm2:3831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3831)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5fd95a1d11d639ca"></a>
## `cn_crypto_sign_keygen`

Generates a cryptographically secure keypair, used for facilitating connect tokens.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `public_key` | `@cn_crypto_sign_public_t` | Receives the public verification key of the generated signing-key pair. † |
| `secret_key` | `@cn_crypto_sign_secret_t` | Receives the secret signing key of the generated key pair. † |

```c
void cn_crypto_sign_keygen ( cn_crypto_sign_public_t * public_key , cn_crypto_sign_secret_t * secret_key )
```

**Native result:** `void`.

**Call shape [`cn_crypto_sign_keygen`](../net.lm2#L3955):**

```lm2
net\cute_net\cn_crypto_sign_keygen(input_public_key input_secret_key)
```

**Implementation in header:** [cute_net.h:5402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5402) · [LMX adapter: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947)

Source: [cute_net.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-297) · [LMX adapter: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947) · [cute_net.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-300) · [LMX adapter: net.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3947)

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

**Call shape [`cn_endpoint_equals`](../net.lm2#L3742):**

```lm2
net\cute_net\cn_endpoint_equals(input_a input_b)
```

**Implementation in header:** [cute_net.h:4898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4898) · [LMX adapter: net.lm2:3735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3735)

Source: [cute_net.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-279) · [LMX adapter: net.lm2:3735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3735)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6d407134d422aa73"></a>
## `cn_endpoint_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `endpoint` | `@cn_endpoint_t` | Destination endpoint structure receiving the parsed IP address and port. † |
| `address_and_port_string` | `const: @char` | Text representation of the IP address and port to parse. † |

**LMX result type:** `int`.

```c
int cn_endpoint_init ( cn_endpoint_t * endpoint , const char * address_and_port_string )
```

**Native result:** `int`.

**Call shape [`cn_endpoint_init`](../net.lm2#L3967):**

```lm2
net\cute_net\cn_endpoint_init(input_endpoint input_address_and_port_string)
```

**Implementation in header:** [cute_net.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4817) · [LMX adapter: net.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3960)

Source: [cute_net.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-277) · [LMX adapter: net.lm2:3960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3960)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_endpoint"></a>
**Parse a node address and compare endpoints**

An endpoint combines an IP address and a port number. Parse 127.0.0.1:4000 and format the result back as text.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCuteEndpoint:
    return: int
    run:
        net\cute_net\cn_endpoint_t: first
        net\cute_net\cn_endpoint_t: restored
        net\cute_net\cn_endpoint_t: other
        [128]char: text
        Standard\assert(net\cute_net\cn_endpoint_init(@first "127.0.0.1:4000") = 0)
        net\cute_net\cn_endpoint_to_string(first @text[0] 128)
        Standard\assert(Standard\strcmp(@text[0] "127.0.0.1:4000") = 0)
        Standard\assert(net\cute_net\cn_endpoint_init(@restored @text[0]) = 0 && net\cute_net\cn_endpoint_equals(first restored))
        Standard\assert(net\cute_net\cn_endpoint_init(@other "127.0.0.1:4001") = 0 && net\cute_net\cn_endpoint_equals(first other) = 0)
        Standard\assert(net\cute_net\cn_endpoint_init(@other "invalid") != 0)
        Standard\puts("endpoint = 127.0.0.1:4000; port change detected")
        return: 0
```

Parsing that text produces an equal endpoint. Port 4001 identifies a different endpoint, and invalid text is rejected; no socket is opened.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_endpoint.lm3&lang=en&ref=main#line-1)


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

**Call shape [`cn_endpoint_to_string`](../net.lm2#L3826):**

```lm2
net\cute_net\cn_endpoint_to_string(input_endpoint input_buffer input_buffer_size)
```

**Implementation in header:** [cute_net.h:4858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-4858) · [LMX adapter: net.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3818)

Source: [cute_net.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-278) · [LMX adapter: net.lm2:3818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3818)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_819d63a9f80afa8d"></a>
## `cn_error_failure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `details` | `const: @char` | Human-readable explanation attached to the failure result. † |

**LMX result type:** `cn_result_t`.

```c
CN_INLINE cn_result_t cn_error_failure ( const char * details )
```

**Native result:** `CN_INLINE cn_result_t`.

**Call shape [`cn_error_failure`](../net.lm2#L3813):**

```lm2
net\cute_net\cn_error_failure(input_details)
```

**Implementation in header:** [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-576) · [LMX adapter: net.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3808)

Source: [cute_net.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-576) · [LMX adapter: net.lm2:3808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3808)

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

**Call shape [`cn_error_success`](../net.lm2#L4195):**

```lm2
net\cute_net\cn_error_success()
```

**Implementation in header:** [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-577) · [LMX adapter: net.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4190)

Source: [cute_net.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-577) · [LMX adapter: net.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_93ec65605d376fc0"></a>
## `cn_generate_connect_token`

Generates a connect token, useable by clients to authenticate and securely connect to a server. You can use this function whenever a validated client wants to join your game servers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `application_id` | `uint64_t` | A unique number to identify your game, can be whatever value you like. This must be the same number as in `cn_client_create` and `cn_server_create`. |
| `creation_timestamp` | `uint64_t` | A unix timestamp of the current time. |
| `client_to_server_key` | `const: @cn_crypto_key_t` | A unique key for this connect token for the client to encrypt packets, and server to decrypt packets. This can be generated with `cn_crypto_generate_key` on your web service. |
| `server_to_client_key` | `const: @cn_crypto_key_t` | A unique key for this connect token for the server to encrypt packets, and the client to decrypt packets. This can be generated with `cn_crypto_generate_key` on your web service. |
| `expiration_timestamp` | `uint64_t` | A unix timestamp for when this connect token expires and becomes invalid. |
| `handshake_timeout` | `uint32_t` | The number of seconds the connection will stay alive during the handshake process before the client and server reject the handshake process as failed. |
| `address_count` | `int` | Must be from 1 to 32 (inclusive). The number of addresses in `address_list`. |
| `address_list` | `const: @@char` | A list of game servers the client can try connecting to, of length `address_count`. |
| `client_id` | `uint64_t` | The unique client identifier. |
| `user_data` | `const: @uint8_t` | Optional buffer of data of `CN_CONNECT_TOKEN_USER_DATA_SIZE` (256) bytes. Can be NULL. |
| `shared_secret_key` | `const: @cn_crypto_sign_secret_t` | Only your webservice and game servers know this key. |
| `token_ptr_out` | `@uint8_t` | Pointer to your buffer, should be `CN_CONNECT_TOKEN_SIZE` bytes large. |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_generate_connect_token ( uint64_t application_id , uint64_t creation_timestamp , const cn_crypto_key_t * client_to_server_key , const cn_crypto_key_t * server_to_client_key , uint64_t expiration_timestamp , uint32_t handshake_timeout , int address_count , const char * * address_list , uint64_t client_id , const uint8_t * user_data , const cn_crypto_sign_secret_t * shared_secret_key , uint8_t * token_ptr_out )
```

**Native result:** `cn_result_t`.

**Call shape [`cn_generate_connect_token`](../net.lm2#L4186):**

```lm2
net\cute_net\cn_generate_connect_token(input_application_id input_creation_timestamp input_client_to_server_key input_server_to_client_key input_expiration_timestamp input_handshake_timeout input_address_count input_address_list input_client_id input_user_data input_shared_secret_key input_token_ptr_out)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [cute_net.h:5570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-5570) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149)

Source: [cute_net.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-302) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-318) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-329) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-330) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-319) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-331) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-322) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-321) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-326) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-327) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-324) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-333) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-334) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149) · [cute_net.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-332) · [LMX adapter: net.lm2:4149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4149)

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

**Call shape [`cn_is_error`](../net.lm2#L3762):**

```lm2
net\cute_net\cn_is_error(input_result)
```

**Implementation in header:** [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-575) · [LMX adapter: net.lm2:3757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3757)

Source: [cute_net.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-575) · [LMX adapter: net.lm2:3757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3757)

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

**Call shape [`cn_server_config_defaults`](../net.lm2#L4203):**

```lm2
net\cute_net\cn_server_config_defaults()
```

**Implementation in header:** [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446) · [LMX adapter: net.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4198)

Source: [cute_net.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-446) · [LMX adapter: net.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4198)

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

**Call shape [`cn_server_create`](../net.lm2#L3783):**

```lm2
net\cute_net\cn_server_create(input_config)
```

**Implementation in header:** [cute_net.h:9118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9118) · [LMX adapter: net.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3777)

Source: [cute_net.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-457) · [LMX adapter: net.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3777)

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

**Call shape [`cn_server_destroy`](../net.lm2#L4256):**

```lm2
net\cute_net\cn_server_destroy(input_server)
```

**Implementation in header:** [cute_net.h:9133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9133) · [LMX adapter: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4252)

Source: [cute_net.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-458) · [LMX adapter: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4252)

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

**Call shape [`cn_server_disconnect_client`](../net.lm2#L4098):**

```lm2
net\cute_net\cn_server_disconnect_client(input_server input_client_index input_notify_client)
```

**Implementation in header:** [cute_net.h:9283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9283) · [LMX adapter: net.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4090)

Source: [cute_net.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-510) · [LMX adapter: net.lm2:4090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4090)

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

**Call shape [`cn_server_enable_network_simulator`](../net.lm2#L4030):**

```lm2
net\cute_net\cn_server_enable_network_simulator(input_server input_latency input_jitter input_drop_chance input_duplicate_chance)
```

**Implementation in header:** [cute_net.h:9311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9311) · [LMX adapter: net.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4017)

Source: [cute_net.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-557) · [LMX adapter: net.lm2:4017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4017)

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

**Call shape [`cn_server_free_packet`](../net.lm2#L4111):**

```lm2
net\cute_net\cn_server_free_packet(input_server input_client_index input_data)
```

**Implementation in header:** [cute_net.h:9276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9276) · [LMX adapter: net.lm2:4103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4103)

Source: [cute_net.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-507) · [LMX adapter: net.lm2:4103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4103)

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

**Call shape [`cn_server_get_incoming_kbps_estimate`](../net.lm2#L4056):**

```lm2
net\cute_net\cn_server_get_incoming_kbps_estimate(input_server input_client_index)
```

**Implementation in header:** [cute_net.h:9328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9328) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

Source: [cute_net.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-560) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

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

**Call shape [`cn_server_get_outgoing_kbps_estimate`](../net.lm2#L4062):**

```lm2
net\cute_net\cn_server_get_outgoing_kbps_estimate(input_server input_client_index)
```

**Implementation in header:** [cute_net.h:9334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9334) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

Source: [cute_net.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-561) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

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

**Call shape [`cn_server_get_packet_loss_estimate`](../net.lm2#L4068):**

```lm2
net\cute_net\cn_server_get_packet_loss_estimate(input_server input_client_index)
```

**Implementation in header:** [cute_net.h:9316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9316) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

Source: [cute_net.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-558) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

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

**Call shape [`cn_server_get_rtt_estimate`](../net.lm2#L4074):**

```lm2
net\cute_net\cn_server_get_rtt_estimate(input_server input_client_index)
```

**Implementation in header:** [cute_net.h:9322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9322) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

Source: [cute_net.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-559) · [LMX adapter: net.lm2:4049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4049)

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

**Call shape [`cn_server_is_client_connected`](../net.lm2#L4085):**

```lm2
net\cute_net\cn_server_is_client_connected(input_server input_client_index)
```

<a id="worked-capi_8a777f03aeffb190"></a>
**LMX example · `cn_server_is_client_connected`**

Record the answer from `cn_server_is_client_connected` and count true results.

```lm2
int: matches := 0
native_bool: flag := net\cute_net\cn_server_is_client_connected(server client_index)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [cute_net.h:9300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9300) · [LMX adapter: net.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4078)

Source: [cute_net.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-538) · [LMX adapter: net.lm2:4078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4078)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d16859e2d296079"></a>
## `cn_server_pop_event`

Server events notify of when a client connects/disconnects, or has sent a payload packet. You must free the payload packets with `cn_server_free_packet` when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `event` | `@cn_server_event_t` | Receives the next connection, disconnection or packet event, including its client and event-specific data. † |

**LMX result type:** `native_bool`.

```c
bool cn_server_pop_event ( cn_server_t * server , cn_server_event_t * event )
```

**Native result:** `bool`.

**Call shape [`cn_server_pop_event`](../net.lm2#L4126):**

```lm2
net\cute_net\cn_server_pop_event(input_server input_event)
```

<a id="worked-capi_8d16859e2d296079"></a>
**LMX example · `cn_server_pop_event`**

Record the answer from `cn_server_pop_event` and count true results.

```lm2
int: matches := 0
native_bool: flag := net\cute_net\cn_server_pop_event(server event)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [cute_net.h:9271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9271) · [LMX adapter: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4116)

Source: [cute_net.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-502) · [LMX adapter: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4116) · [cute_net.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-506) · [LMX adapter: net.lm2:4116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ada3ae9978b32df"></a>
## `cn_server_send`

Sends a packet to the client. If the packet size is too large (over 1k bytes) it will be split up and sent in smaller chunks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `packet` | `const: @` | Application payload bytes to queue for transmission to the peer. † |
| `size` | `int` | Number of application payload bytes to transmit. † |
| `client_index` | `int` | Index of the connected-client slot addressed by this operation. † |
| `send_reliably` | `native_bool` | True requests acknowledged, retried and ordered delivery; false requests ordinary unreliable delivery. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_server_send ( cn_server_t * server , const void * packet , int size , int client_index , bool send_reliably )
```

**Native result:** `cn_result_t`.

**Call shape [`cn_server_send`](../net.lm2#L4012):**

```lm2
net\cute_net\cn_server_send(input_server input_packet input_size input_client_index input_send_reliably)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [cute_net.h:9290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9290) · [LMX adapter: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3996)

Source: [cute_net.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-512) · [LMX adapter: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3996) · [cute_net.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-537) · [LMX adapter: net.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3996)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f50bd2ed16fd54f"></a>
## `cn_server_set_public_ip`

WARNING -- For test/dev builds only!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `address_and_port` | `const: @char` | Public address and port advertised for clients to reach this server. † |

```c
void cn_server_set_public_ip ( cn_server_t * server , const char * address_and_port )
```

**Native result:** `void`.

**Call shape [`cn_server_set_public_ip`](../net.lm2#L3991):**

```lm2
net\cute_net\cn_server_set_public_ip(input_server input_address_and_port)
```

<details>
<summary>Details from the library documentation</summary>

If your server runs in the cloud with a public ip (highly recommended) this function is not at all necessary. However,
for testing purposes a lot of developers want to start out with port forwarding on their personal machine. Unfortunately
routers nowadays will likely act as your public IP. The connect token a client uses must use the router's IP address. As
the token is opened up by the server the server will notice it's local IP (something like 192.168.1.3) will not match the
the server's public ip listed in the connect token, causing a disconnect.

Instead you may specify the server to match against it's *local IP*, instead of the public IP. This of course compromises
the entire security design, but it's a great way to get going before learning how to setup a proper dedicated server with
a real public IP address.

For some more info/context you can see the original GitHub issue on this topic: https://github.com/RandyGaul/cute_headers/issues/344

</details>

**Implementation in header:** [cute_net.h:9305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9305) · [LMX adapter: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3984)

Source: [cute_net.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-540) · [LMX adapter: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3984) · [cute_net.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-555) · [LMX adapter: net.lm2:3984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3984)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea836941380d6452"></a>
## `cn_server_start`

Starts up the server, ready to receive new client connections.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `server` | `@cn_server_t` | Server state holding the listening socket, connected-client slots and packet queues. † |
| `address_and_port` | `const: @char` | Local address and port on which the server binds its UDP socket. † |

**LMX result type:** `cn_result_t`.

```c
cn_result_t cn_server_start ( cn_server_t * server , const char * address_and_port )
```

**Native result:** `cn_result_t`.

**Call shape [`cn_server_start`](../net.lm2#L3980):**

```lm2
net\cute_net\cn_server_start(input_server input_address_and_port)
```

<details>
<summary>Details from the library documentation</summary>

Please note that not all users will be able to access an ipv6 server address, so it might
be good to also provide a way to connect through ipv4.

</details>

**Implementation in header:** [cute_net.h:9143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9143) · [LMX adapter: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3972)

Source: [cute_net.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-460) · [LMX adapter: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3972) · [cute_net.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-466) · [LMX adapter: net.lm2:3972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3972)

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

**Call shape [`cn_server_stop`](../net.lm2#L4261):**

```lm2
net\cute_net\cn_server_stop(input_server)
```

**Implementation in header:** [cute_net.h:9160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9160) · [LMX adapter: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4252)

Source: [cute_net.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-467) · [LMX adapter: net.lm2:4252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4252)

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

**Call shape [`cn_server_update`](../net.lm2#L4044):**

```lm2
net\cute_net\cn_server_update(input_server input_dt input_current_time)
```

**Implementation in header:** [cute_net.h:9188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-9188) · [LMX adapter: net.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4035)

Source: [cute_net.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_net.h&lang=en#line-509) · [LMX adapter: net.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4035)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Repository: cute_net](https://github.com/RandyGaul/cute_headers)
