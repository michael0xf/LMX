# systems:enet — method reference

Pinned source version: `v1.3.18`. License: MIT.

<a id="example"></a>
## LMX example · `enet_list_size`

Initialize an ENet list with `enet_list_clear` and insert three distinct nodes. Check the queue length.

```lm2
QueuedItems:
    @net\enet\ENetList: queue
    return: size_t
    run:
        return: net\enet\enet_list_size(queue)
```

The function counts 3 nodes, excluding the list’s sentinel.

[`enet_list_size`](#method-capi_7c035c48814806b1)

## Practical examples

- [Extend an ENet packet before sending it](#scenario-more_systems_enet_packet_resize)

## Function examples

[`enet_host_channel_limit`](#worked-capi_031a97569f2c730e) · [`enet_linked_version`](#worked-capi_e9f8f3732a9cfb93) · [`enet_packet_resize`](#worked-capi_f5b2ccadcaf39144) · [`enet_peer_receive`](#worked-capi_289a493a5e43989a)

[`enet_protocol_command_size`](#worked-capi_b5516530af5164eb) · [`enet_time_get`](#worked-capi_ba04ff619bdb43b3)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_19318b3d400c50b3"></a>
## `enet_address_get_host`

Attempts to do a reverse lookup of the host field in the address parameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `const: @ENetAddress` | address used for reverse lookup |
| `hostName` | `@char` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

**LMX result type:** `int`.

```c
ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )
```

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape [`enet_address_get_host`](../net.lm2#L9453):**

```lm2
net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
```

**C implementation — source variants:** [unix.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-192) · [win32.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-121)

Source: [enet.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-550) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442) · [enet.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-558) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:558 (enet: enet_address_get_host)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-558) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)


<a id="method-capi_1eef69c015e6b309"></a>
## `enet_address_get_host_ip`

Gives the printable form of the IP address specified in the address parameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `const: @ENetAddress` | address printed |
| `hostName` | `@char` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

**LMX result type:** `int`.

```c
ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )
```

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape [`enet_address_get_host_ip`](../net.lm2#L9462):**

```lm2
net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
```

**C implementation — source variants:** [unix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-172) · [win32.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-105)

Source: [enet.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-540) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442) · [enet.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-548) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:548 (enet: enet_address_get_host_ip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-548) · [LMX adapter: net.lm2:9442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9442)


<a id="method-capi_d6f0944f0ff4b699"></a>
## `enet_address_set_host`

Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@ENetAddress` | destination to store resolved address |
| `hostName` | `const: @char` | host name to lookup |

**LMX result type:** `int`.

```c
ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )
```

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape [`enet_address_set_host`](../net.lm2#L9078):**

```lm2
net\enet\enet_address_set_host(input_address input_hostName)
```

**C implementation — source variants:** [unix.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-117) · [win32.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-90)

Source: [enet.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-530) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068) · [enet.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-538) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:538 (enet: enet_address_set_host)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-538) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)


<a id="method-capi_23884bc6b11fd201"></a>
## `enet_address_set_host_ip`

Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@ENetAddress` | destination to store the parsed IP address |
| `hostName` | `const: @char` | IP address to parse |

**LMX result type:** `int`.

```c
ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )
```

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape [`enet_address_set_host_ip`](../net.lm2#L9087):**

```lm2
net\enet\enet_address_set_host_ip(input_address input_hostName)
```

**C implementation — source variants:** [unix.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-104) · [win32.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-64)

Source: [enet.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-520) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068) · [enet.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-528) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:528 (enet: enet_address_set_host_ip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-528) · [LMX adapter: net.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9068)


<a id="method-capi_b3a8b3aa63ccd350"></a>
## `enet_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @ENetBuffer` | Byte-buffer segments whose concatenation is checksummed. † |
| `arg2` | `size_t` | Number of byte-buffer segments in the supplied buffer array. † |

**LMX result type:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_crc32`](../net.lm2#L9496):**

```lm2
net\enet\enet_crc32(input_arg1 input_arg2)
```

**C implementation:** [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

Source: [enet.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-565) · [LMX adapter: net.lm2:9489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9489) · [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:565 (enet: enet_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-565) · [LMX adapter: net.lm2:9489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9489)


<a id="method-capi_d687bcd92a334e83"></a>
## `enet_deinitialize`

Shuts down ENet globally. Should be called when a program that has initialized ENet exits.

### Arguments

No arguments.

```c
ENET_API void enet_deinitialize ( void )
```

**Native result:** `void`.

**Call shape [`enet_deinitialize`](../net.lm2#L9547):**

```lm2
net\enet\enet_deinitialize()
```

**C implementation — source variants:** [unix.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-73) · [win32.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-38)

Source: [enet.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-470) · [LMX adapter: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9542) · [enet.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-474) · [LMX adapter: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9542)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:474 (enet: enet_deinitialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-474) · [LMX adapter: net.lm2:9542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9542)


<a id="method-capi_d538aad89a218910"></a>
## `enet_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Memory allocated by ENet to release. † |

```c
extern void enet_free ( void * )
```

**Native result:** `void`.

**Call shape [`enet_free`](../net.lm2#L9556):**

```lm2
net\enet\enet_free(input_arg1)
```

**C implementation:** [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-49)

Source: [callbacks.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-22) · [LMX adapter: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9552) · [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-49)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: callbacks.h:22 (enet: enet_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-22) · [LMX adapter: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9552)


<a id="method-capi_66940a52dc133bf4"></a>
## `enet_host_bandwidth_limit`

Adjusts the bandwidth limits of a host. the incoming and outgoing bandwidth parameters are identical in function to those specified in enet_host_create().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to adjust |
| `arg2` | `enet_uint32` | new incoming bandwidth |
| `arg3` | `enet_uint32` | new outgoing bandwidth |

```c
ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_host_bandwidth_limit`](../net.lm2#L9101):**

```lm2
net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [host.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-331)

Source: [host.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-323) · [enet.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-577) · [LMX adapter: net.lm2:9092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9092)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:577 (enet: enet_host_bandwidth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-577) · [LMX adapter: net.lm2:9092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9092)


<a id="method-capi_cfc8bbf50881d96e"></a>
## `enet_host_bandwidth_throttle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | Local ENet host containing its socket, peers, event queues and bandwidth/compression settings. † |

```c
extern void enet_host_bandwidth_throttle ( ENetHost * )
```

**Native result:** `void`.

**Call shape [`enet_host_bandwidth_throttle`](../net.lm2#L9581):**

```lm2
net\enet\enet_host_bandwidth_throttle(input_arg1)
```

**C implementation:** [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

Source: [enet.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-578) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576) · [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:578 (enet: enet_host_bandwidth_throttle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-578) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576)


<a id="method-capi_4dcc7ce8c879559e"></a>
## `enet_host_broadcast`

Queues a packet to be sent to all peers associated with the host.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host on which to broadcast the packet |
| `arg2` | `enet_uint8` | channel on which to broadcast |
| `arg3` | `@ENetPacket` | packet to broadcast |

```c
ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )
```

**Native result:** `void`.

**Call shape [`enet_host_broadcast`](../net.lm2#L9115):**

```lm2
net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [host.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-272)

Source: [host.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-266) · [enet.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-573) · [LMX adapter: net.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:573 (enet: enet_host_broadcast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-573) · [LMX adapter: net.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9106)


<a id="method-capi_031a97569f2c730e"></a>
## `enet_host_channel_limit`

Limits the maximum allowed channels of future incoming connections.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to limit |
| `arg2` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |

```c
ENET_API void enet_host_channel_limit ( ENetHost * , size_t )
```

**Native result:** `void`.

**Call shape [`enet_host_channel_limit`](../net.lm2#L9190):**

```lm2
net\enet\enet_host_channel_limit(input_arg1 input_arg2)
```

<a id="worked-capi_031a97569f2c730e"></a>
**LMX example · `enet_host_channel_limit`**

Count calls to `enet_host_channel_limit` while processing the next item.

```lm2
if: hasItem
    net\enet\enet_host_channel_limit(inputENetHost1 inputSizeT2)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [host.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-311)

Source: [host.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-306) · [enet.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-576) · [LMX adapter: net.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:576 (enet: enet_host_channel_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-576) · [LMX adapter: net.lm2:9182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9182)


<a id="method-capi_9231fb418f86124f"></a>
## `enet_host_check_events`

Checks for any queued events on the host and dispatches one if available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to check for events |
| `arg2` | `@ENetEvent` | an event structure where event details will be placed if available |

**LMX result type:** `int`.

```c
ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )
```

**Result:** > 0 if an event was dispatched
0 if no events are available
< 0 on failure

**Call shape [`enet_host_check_events`](../net.lm2#L9129):**

```lm2
net\enet\enet_host_check_events(input_arg1 input_arg2)
```

**C implementation:** [protocol.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1769)

Source: [protocol.c:1759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1759) · [enet.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-570) · [LMX adapter: net.lm2:9120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:570 (enet: enet_host_check_events)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-570) · [LMX adapter: net.lm2:9120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9120)


<a id="method-capi_07cc1209f93ed7b7"></a>
## `enet_host_compress`

Sets the packet compressor the host should use to compress and decompress packets.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to enable or disable compression for |
| `arg2` | `const: @ENetCompressor` | callbacks for for the packet compressor; if NULL, then compression is disabled |

```c
ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )
```

**Native result:** `void`.

**Call shape [`enet_host_compress`](../net.lm2#L9177):**

```lm2
net\enet\enet_host_compress(input_arg1 input_arg2)
```

**C implementation:** [host.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-295)

Source: [host.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-290) · [enet.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-574) · [LMX adapter: net.lm2:9170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9170)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:574 (enet: enet_host_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-574) · [LMX adapter: net.lm2:9170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9170)


<a id="method-capi_9c5b94a085865ed4"></a>
## `enet_host_compress_with_range_coder`

Sets the packet compressor the host should use to the default range coder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `host` | `@ENetHost` | host to enable the range coder for |

**LMX result type:** `int`.

```c
ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_host_compress_with_range_coder`](../net.lm2#L9604):**

```lm2
net\enet\enet_host_compress_with_range_coder(input_host)
```

**C implementation:** [compress.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-638)

Source: [compress.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-633) · [enet.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-575) · [LMX adapter: net.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9597)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:575 (enet: enet_host_compress_with_range_coder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-575) · [LMX adapter: net.lm2:9597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9597)


<a id="method-capi_cc3996afb49ea388"></a>
## `enet_host_connect`

Initiates a connection to a foreign host. The peer returned will have not completed the connection until enet_host_service() notifies of an ENET_EVENT_TYPE_CONNECT event for the peer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host seeking the connection |
| `arg2` | `const: @ENetAddress` | destination for the connection |
| `arg3` | `size_t` | number of channels to allocate |
| `arg4` | `enet_uint32` | user data supplied to the receiving host |

**LMX result type:** `@ENetPeer`.

```c
ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )
```

**Result:** a peer representing the foreign host on success, NULL on failure

**Call shape [`enet_host_connect`](../net.lm2#L9165):**

```lm2
net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [host.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-184)

Source: [host.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-174) · [enet.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-569) · [LMX adapter: net.lm2:9151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:569 (enet: enet_host_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-569) · [LMX adapter: net.lm2:9151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9151)


<a id="method-capi_d2bf17e64f0360d4"></a>
## `enet_host_create`

Creates a host for communicating to peers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @ENetAddress` | the address at which other peers may connect to this host.  If NULL, then no peers may connect to the host. |
| `arg2` | `size_t` | the maximum number of peers that should be allocated for the host. |
| `arg3` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |
| `arg4` | `enet_uint32` | downstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |
| `arg5` | `enet_uint32` | upstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |

**LMX result type:** `@ENetHost`.

```c
ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )
```

**Result:** the host on success and NULL on failure

**Call shape [`enet_host_create`](../net.lm2#L9484):**

```lm2
net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

<details>
<summary>Details from the library documentation</summary>

ENet will strategically drop packets on specific sides of a connection between hosts
to ensure the host's bandwidth is not overwhelmed.  The bandwidth parameters also determine
the window size of a connection which limits the amount of reliable packets that may be in transit
at any given time.

</details>

**C implementation:** [host.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-29)

Source: [host.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-13) · [enet.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-567) · [LMX adapter: net.lm2:9467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:567 (enet: enet_host_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-567) · [LMX adapter: net.lm2:9467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9467)


<a id="method-capi_f2a35b058b676fe3"></a>
## `enet_host_destroy`

Destroys the host and all resources associated with it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | pointer to the host to destroy |

```c
ENET_API void enet_host_destroy ( ENetHost * )
```

**Native result:** `void`.

**Call shape [`enet_host_destroy`](../net.lm2#L9587):**

```lm2
net\enet\enet_host_destroy(input_arg1)
```

**C implementation:** [host.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-141)

Source: [host.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-137) · [enet.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-568) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:568 (enet: enet_host_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-568) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576)


<a id="method-capi_176ee1420728e47a"></a>
## `enet_host_flush`

Sends any queued packets on the host specified to its designated peers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to flush |

```c
ENET_API void enet_host_flush ( ENetHost * )
```

**Native result:** `void`.

**Call shape [`enet_host_flush`](../net.lm2#L9593):**

```lm2
net\enet\enet_host_flush(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

this function need only be used in circumstances where one wishes to send queued packets earlier than in a call to enet_host_service().

</details>

**C implementation:** [protocol.c:1752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1752)

Source: [protocol.c:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1745) · [enet.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-572) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:572 (enet: enet_host_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-572) · [LMX adapter: net.lm2:9576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9576)


<a id="method-capi_f654efcba3a07e3f"></a>
## `enet_host_random`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | Local ENet host containing its socket, peers, event queues and bandwidth/compression settings. † |

**LMX result type:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random ( ENetHost * )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_host_random`](../net.lm2#L9572):**

```lm2
net\enet\enet_host_random(input_arg1)
```

**C implementation:** [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

Source: [enet.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-580) · [LMX adapter: net.lm2:9566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9566) · [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:580 (enet: enet_host_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-580) · [LMX adapter: net.lm2:9566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9566)


<a id="method-capi_77aa20150b1ea626"></a>
## `enet_host_random_seed`

### Arguments

No arguments.

**LMX result type:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random_seed ( void )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_host_random_seed`](../net.lm2#L9515):**

```lm2
net\enet\enet_host_random_seed()
```

**C implementation — source variants:** [unix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-78) · [win32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-46)

Source: [enet.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-579) · [LMX adapter: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:579 (enet: enet_host_random_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-579) · [LMX adapter: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9510)


<a id="method-capi_3153064a9e075cfd"></a>
## `enet_host_service`

Waits for events on the host specified and shuttles packets between the host and its peers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to service |
| `arg2` | `@ENetEvent` | an event structure where event details will be placed if one occurs if event == NULL then no events will be delivered |
| `arg3` | `enet_uint32` | number of milliseconds that ENet should wait for events |

**LMX result type:** `int`.

```c
ENET_API int enet_host_service ( ENetHost * , ENetEvent * , enet_uint32 )
```

**Result:** > 0 if an event occurred within the specified time limit
0 if no event occurred
< 0 on failure

**Call shape [`enet_host_service`](../net.lm2#L9146):**

```lm2
net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Details from the library documentation</summary>

enet_host_service should be called fairly regularly for adequate performance

</details>

**C implementation:** [protocol.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1794)

Source: [protocol.c:1780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1780) · [enet.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-571) · [LMX adapter: net.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9134)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:571 (enet: enet_host_service)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-571) · [LMX adapter: net.lm2:9134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9134)


<a id="method-capi_0999b4a7787886f9"></a>
## `enet_initialize`

Initializes ENet globally. Must be called prior to using any functions in ENet.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ENET_API int enet_initialize ( void )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_initialize`](../net.lm2#L9531):**

```lm2
net\enet\enet_initialize()
```

**C implementation — source variants:** [unix.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-67) · [win32.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-16)

Source: [enet.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-454) · [LMX adapter: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9524) · [enet.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-459) · [LMX adapter: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:459 (enet: enet_initialize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-459) · [LMX adapter: net.lm2:9524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9524)


<a id="method-capi_f2b4f130166b8ba7"></a>
## `enet_initialize_with_callbacks`

Initializes ENet globally and supplies user-overridden callbacks. Must be called prior to using any functions in ENet. Do not use enet_initialize() if you use this variant. Make sure the ENetCallbacks structure is zeroed out so that any additional callbacks added in future versions will be properly ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `version` | `ENetVersion` | the constant ENET_VERSION should be supplied so ENet knows which version of ENetCallbacks struct to use |
| `inits` | `const: @ENetCallbacks` | user-overridden callbacks where any NULL callbacks will use ENet's defaults |

**LMX result type:** `int`.

```c
ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_initialize_with_callbacks`](../net.lm2#L9046):**

```lm2
net\enet\enet_initialize_with_callbacks(input_version input_inits)
```

**C implementation:** [callbacks.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-11)

Source: [enet.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-461) · [LMX adapter: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9034) · [enet.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-468) · [LMX adapter: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9034)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:468 (enet: enet_initialize_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-468) · [LMX adapter: net.lm2:9034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9034)


<a id="method-capi_e9f8f3732a9cfb93"></a>
## `enet_linked_version`

Gives the linked version of the ENet library.

### Arguments

No arguments.

**LMX result type:** `ENetVersion`.

```c
ENET_API ENetVersion enet_linked_version ( void )
```

**Result:** the version number

**Call shape [`enet_linked_version`](../net.lm2#L9507):**

```lm2
net\enet\enet_linked_version()
```

<a id="worked-capi_e9f8f3732a9cfb93"></a>
**LMX example · `enet_linked_version`**

Collect the inputs of `enet_linked_version` in one method description.

```lm2
ReadEnetLinkedVersion:
    return: net\enet\ENetVersion
    run:
        return: net\enet\enet_linked_version()
```

Calling `run` yields a `ENetVersion` value that another method of the same input type can receive.

**C implementation:** [callbacks.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-32)

Source: [enet.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-476) · [LMX adapter: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9500) · [enet.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-480) · [LMX adapter: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9500)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:480 (enet: enet_linked_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-480) · [LMX adapter: net.lm2:9500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9500)


<a id="method-capi_d53b4e0c569f3d19"></a>
## `enet_list_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetList` | Intrusive linked-list head whose membership is inspected or reset. † |

```c
extern void enet_list_clear ( ENetList * )
```

**Native result:** `void`.

**Call shape [`enet_list_clear`](../net.lm2#L9622):**

```lm2
net\enet\enet_list_clear(input_arg1)
```

**C implementation:** [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-14)

Source: [list.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-23) · [LMX adapter: net.lm2:9618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9618) · [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: list.h:23 (enet: enet_list_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-23) · [LMX adapter: net.lm2:9618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9618)


<a id="method-capi_a4023ab55bfbac26"></a>
## `enet_list_insert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | List iterator identifying the insertion position or the node to remove. † |
| `arg2` | `@` | Intrusive list node to insert at the selected position. † |

**LMX result type:** `ENetListIterator`.

```c
extern ENetListIterator enet_list_insert ( ENetListIterator , void * )
```

**Native result:** `ENetListIterator`.

**Call shape [`enet_list_insert`](../net.lm2#L8860):**

```lm2
net\enet\enet_list_insert(input_arg1 input_arg2)
```

**C implementation:** [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-21)

Source: [list.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-25) · [LMX adapter: net.lm2:8853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8853) · [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-21)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: list.h:25 (enet: enet_list_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-25) · [LMX adapter: net.lm2:8853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8853)


<a id="method-capi_12239a8a449f4f6a"></a>
## `enet_list_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | List iterator identifying the insertion position or the node to remove. † |
| `arg2` | `@` | First or last node delimiting the list range to move. † |
| `arg3` | `@` | First or last node delimiting the list range to move. † |

**LMX result type:** `ENetListIterator`.

```c
extern ENetListIterator enet_list_move ( ENetListIterator , void * , void * )
```

**Native result:** `ENetListIterator`.

**Call shape [`enet_list_move`](../net.lm2#L8873):**

```lm2
net\enet\enet_list_move(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-44)

Source: [list.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-27) · [LMX adapter: net.lm2:8865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8865) · [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: list.h:27 (enet: enet_list_move)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-27) · [LMX adapter: net.lm2:8865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8865)


<a id="method-capi_a378d1f975619f59"></a>
## `enet_list_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | List iterator identifying the insertion position or the node to remove. † |

**LMX result type:** `@`.

```c
extern void * enet_list_remove ( ENetListIterator )
```

**Native result:** `void *`.

**Call shape [`enet_list_remove`](../net.lm2#L8653):**

```lm2
net\enet\enet_list_remove(input_arg1)
```

**C implementation:** [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-35)

Source: [list.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-26) · [LMX adapter: net.lm2:8648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8648) · [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: list.h:26 (enet: enet_list_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-26) · [LMX adapter: net.lm2:8648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8648)


<a id="method-capi_7c035c48814806b1"></a>
## `enet_list_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetList` | Intrusive linked-list head whose membership is inspected or reset. † |

**LMX result type:** `size_t`.

```c
extern size_t enet_list_size ( ENetList * )
```

**Native result:** `size_t`.

**Call shape [`enet_list_size`](../net.lm2#L9614):**

```lm2
net\enet\enet_list_size(input_arg1)
```

**C implementation:** [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-62)

Source: [list.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-29) · [LMX adapter: net.lm2:9609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9609) · [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: list.h:29 (enet: enet_list_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Flist.h&lang=en#line-29) · [LMX adapter: net.lm2:9609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9609)


<a id="method-capi_6934a297d9649cfd"></a>
## `enet_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `size_t` | Requested memory allocation size in bytes. † |

**LMX result type:** `@`.

```c
extern void * enet_malloc ( size_t )
```

**Native result:** `void *`.

**Call shape [`enet_malloc`](../net.lm2#L9689):**

```lm2
net\enet\enet_malloc(input_arg1)
```

**C implementation:** [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-38)

Source: [callbacks.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-17) · [LMX adapter: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9684) · [callbacks.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-21) · [LMX adapter: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9684) · [callbacks.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-17) · [LMX adapter: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9684) · [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-38)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: callbacks.h:21 (enet: enet_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fcallbacks.h&lang=en#line-21) · [LMX adapter: net.lm2:9684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9684)


<a id="method-capi_fb15a872bee1a47c"></a>
## `enet_packet_create`

Creates a packet that may be sent to a peer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @` | initial contents of the packet's data; the packet's data will remain uninitialized if data is NULL. |
| `arg2` | `size_t` | size of the data allocated for this packet |
| `arg3` | `enet_uint32` | flags for this packet as described for the ENetPacket structure. |

**LMX result type:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )
```

**Result:** the packet on success, NULL on failure

**Call shape [`enet_packet_create`](../net.lm2#L9063):**

```lm2
net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [packet.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-20)

Source: [packet.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-13) · [enet.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-562) · [LMX adapter: net.lm2:9051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9051)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:562 (enet: enet_packet_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-562) · [LMX adapter: net.lm2:9051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9051)

<a id="scenario-more_systems_enet_packet_resize"></a>
**Extend an ENet packet before sending it**

Create a reliable four-byte packet and expand it to six bytes. The packet owns a copy of its payload; no network connection is needed.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_enet.lm2"

MoreSystemsEnetPacketResize:
    return: int
    run:
        []uchar: first := [1 2 3 4]
        @net\enet\ENetPacket: packet := net\enet\enet_packet_create(@first[0] 4 EnetNative\ENET_PACKET_FLAG_RELIABLE())
        Standard\assert(packet != 0 && packet\dataLength = 4)
        Standard\assert(net\enet\enet_packet_resize(packet 6) = 0)
        Standard\assert(packet\dataLength = 6 && Standard\memcmp(packet\data @first[0] 4) = 0)
        packet\data[4] := 5
        packet\data[5] := 6
        Standard\assert(packet\data[0] = 1 && packet\data[5] = 6)
        Standard\assert(packet\flags & EnetNative\ENET_PACKET_FLAG_RELIABLE())
        net\enet\enet_packet_destroy(packet)
        Standard\puts("ENet packet: 6 bytes, reliable flag preserved")
        return: 0
```

The first four bytes survive resizing and the application fills the final two. Check the length and contents, then destroy the packet.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_enet_packet_resize.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bc4f91bd7cb1a65d"></a>
## `enet_packet_destroy`

Destroys the packet and deallocates its data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPacket` | packet to be destroyed |

```c
ENET_API void enet_packet_destroy ( ENetPacket * )
```

**Native result:** `void`.

**Call shape [`enet_packet_destroy`](../net.lm2#L9632):**

```lm2
net\enet\enet_packet_destroy(input_arg1)
```

**C implementation:** [packet.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-57)

Source: [packet.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-53) · [enet.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-563) · [LMX adapter: net.lm2:9627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9627)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:563 (enet: enet_packet_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-563) · [LMX adapter: net.lm2:9627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9627)


<a id="method-capi_f5b2ccadcaf39144"></a>
## `enet_packet_resize`

Attempts to resize the data in the packet to length specified in the dataLength parameter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPacket` | packet to resize |
| `arg2` | `size_t` | new size for the packet data |

**LMX result type:** `int`.

```c
ENET_API int enet_packet_resize ( ENetPacket * , size_t )
```

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_packet_resize`](../net.lm2#L9204):**

```lm2
net\enet\enet_packet_resize(input_arg1 input_arg2)
```

<a id="worked-capi_f5b2ccadcaf39144"></a>
**LMX example · `enet_packet_resize`**

Check whether `enet_packet_resize` succeeded.

```lm2
int:
    status := net\enet\enet_packet_resize(inputENetPacket1 inputSizeT2)
    succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

**C implementation:** [packet.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-77)

Source: [packet.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-70) · [enet.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-564) · [LMX adapter: net.lm2:9195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9195)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:564 (enet: enet_packet_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-564) · [LMX adapter: net.lm2:9195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9195)


<a id="method-capi_c325e5a3b04d492e"></a>
## `enet_peer_disconnect`

Request a disconnection from a peer. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_disconnect`](../net.lm2#L9229):**

```lm2
net\enet\enet_peer_disconnect(input_arg1 input_arg2)
```

**C implementation:** [peer.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-538)

Source: [peer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-531) · [enet.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-588) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:588 (enet: enet_peer_disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-588) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)


<a id="method-capi_1950d17151ecb8c9"></a>
## `enet_peer_disconnect_later`

Request a disconnection from a peer, but only after all queued outgoing packets are sent. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_disconnect_later`](../net.lm2#L9237):**

```lm2
net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
```

**C implementation:** [peer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-592)

Source: [peer.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-585) · [enet.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-590) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:590 (enet: enet_peer_disconnect_later)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-590) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)


<a id="method-capi_6060085453caaf07"></a>
## `enet_peer_disconnect_now`

Force an immediate disconnection from a peer. No ENET_EVENT_DISCONNECT event will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to disconnect |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_disconnect_now`](../net.lm2#L9246):**

```lm2
net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
```

**C implementation:** [peer.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-507)

Source: [peer.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-499) · [enet.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-589) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:589 (enet: enet_peer_disconnect_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-589) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)


<a id="method-capi_7dc1e2c6dd57cb4c"></a>
## `enet_peer_dispatch_incoming_reliable_commands`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@ENetChannel` | Peer channel state with sequencing and pending reliable/unreliable incoming commands. † |
| `arg3` | `@ENetIncomingCommand` | Queued received command with its packet and fragment/reassembly state. † |

```c
extern void enet_peer_dispatch_incoming_reliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Native result:** `void`.

**Call shape [`enet_peer_dispatch_incoming_reliable_commands`](../net.lm2#L9307):**

```lm2
net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

Source: [enet.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-600) · [LMX adapter: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9298) · [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:600 (enet: enet_peer_dispatch_incoming_reliable_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-600) · [LMX adapter: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9298)


<a id="method-capi_121daf251e11445c"></a>
## `enet_peer_dispatch_incoming_unreliable_commands`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@ENetChannel` | Peer channel state with sequencing and pending reliable/unreliable incoming commands. † |
| `arg3` | `@ENetIncomingCommand` | Queued received command with its packet and fragment/reassembly state. † |

```c
extern void enet_peer_dispatch_incoming_unreliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Native result:** `void`.

**Call shape [`enet_peer_dispatch_incoming_unreliable_commands`](../net.lm2#L9315):**

```lm2
net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

Source: [enet.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-599) · [LMX adapter: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9298) · [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:599 (enet: enet_peer_dispatch_incoming_unreliable_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-599) · [LMX adapter: net.lm2:9298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9298)


<a id="method-capi_5ae0330c30d19e1f"></a>
## `enet_peer_has_outgoing_commands`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |

**LMX result type:** `int`.

```c
extern int enet_peer_has_outgoing_commands ( ENetPeer * )
```

**Native result:** `int`.

**Call shape [`enet_peer_has_outgoing_commands`](../net.lm2#L9643):**

```lm2
net\enet\enet_peer_has_outgoing_commands(input_arg1)
```

**C implementation:** [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

Source: [enet.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-594) · [LMX adapter: net.lm2:9637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9637) · [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:594 (enet: enet_peer_has_outgoing_commands)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-594) · [LMX adapter: net.lm2:9637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9637)


<a id="method-capi_41efd8f67f308ac1"></a>
## `enet_peer_on_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |

```c
extern void enet_peer_on_connect ( ENetPeer * )
```

**Native result:** `void`.

**Call shape [`enet_peer_on_connect`](../net.lm2#L9652):**

```lm2
net\enet\enet_peer_on_connect(input_arg1)
```

**C implementation:** [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

Source: [enet.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-601) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647) · [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:601 (enet: enet_peer_on_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-601) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)


<a id="method-capi_59b59a7f1d84b768"></a>
## `enet_peer_on_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |

```c
extern void enet_peer_on_disconnect ( ENetPeer * )
```

**Native result:** `void`.

**Call shape [`enet_peer_on_disconnect`](../net.lm2#L9658):**

```lm2
net\enet\enet_peer_on_disconnect(input_arg1)
```

**C implementation:** [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

Source: [enet.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-602) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647) · [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:602 (enet: enet_peer_on_disconnect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-602) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)


<a id="method-capi_5c9e4bc633700f75"></a>
## `enet_peer_ping`

Sends a ping request to a peer. ping requests factor into the mean round trip time as designated by the roundTripTime field in the ENetPeer structure. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | destination for the ping request |

```c
ENET_API void enet_peer_ping ( ENetPeer * )
```

**Native result:** `void`.

**Call shape [`enet_peer_ping`](../net.lm2#L9666):**

```lm2
net\enet\enet_peer_ping(input_arg1)
```

**C implementation:** [peer.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-446)

Source: [peer.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-438) · [enet.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-584) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:584 (enet: enet_peer_ping)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-584) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)


<a id="method-capi_3c4113e5ab3f07b0"></a>
## `enet_peer_ping_interval`

Sets the interval at which pings will be sent to a peer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | the peer to adjust |
| `arg2` | `enet_uint32` | the interval at which to send pings; defaults to ENET_PEER_PING_INTERVAL if 0 |

```c
ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_ping_interval`](../net.lm2#L9253):**

```lm2
net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

Pings are used both to monitor the liveness of the connection and also to dynamically
adjust the throttle during periods of low traffic so that the throttle has reasonable
responsiveness during traffic spikes.

</details>

**C implementation:** [peer.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-469)

Source: [peer.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-459) · [enet.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-585) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:585 (enet: enet_peer_ping_interval)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-585) · [LMX adapter: net.lm2:9221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9221)


<a id="method-capi_eb73d3dd42a634a3"></a>
## `enet_peer_queue_acknowledgement`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `const: @ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `enet_uint16` | Transmission timestamp from the received command, echoed in its acknowledgement. † |

**LMX result type:** `@ENetAcknowledgement`.

```c
extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )
```

**Native result:** `ENetAcknowledgement *`.

**Call shape [`enet_peer_queue_acknowledgement`](../net.lm2#L9365):**

```lm2
net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

Source: [enet.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-598) · [LMX adapter: net.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9354) · [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:598 (enet: enet_peer_queue_acknowledgement)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-598) · [LMX adapter: net.lm2:9354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9354)


<a id="method-capi_7160313a754e0c09"></a>
## `enet_peer_queue_incoming_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `const: @ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `const: @` | Received packet payload bytes to associate with the queued command. † |
| `arg4` | `size_t` | Length or extent of the data referenced by `data`. † |
| `arg5` | `enet_uint32` | Packet flags describing the reliability/fragment handling of the received data. † |
| `arg6` | `enet_uint32` | Number of fragments belonging to the incoming command/packet. † |

**LMX result type:** `@ENetIncomingCommand`.

```c
extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )
```

**Native result:** `ENetIncomingCommand *`.

**Call shape [`enet_peer_queue_incoming_command`](../net.lm2#L9349):**

```lm2
net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

Source: [enet.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-597) · [LMX adapter: net.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9333) · [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:597 (enet: enet_peer_queue_incoming_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-597) · [LMX adapter: net.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9333)


<a id="method-capi_28692119266604f9"></a>
## `enet_peer_queue_outgoing_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `const: @ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `@ENetPacket` | Packet containing the payload referenced by this outgoing command. † |
| `arg4` | `enet_uint32` | Byte offset of this command fragment within the packet payload. † |
| `arg5` | `enet_uint16` | Number of packet payload bytes assigned to this command fragment. † |

**LMX result type:** `@ENetOutgoingCommand`.

```c
extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )
```

**Native result:** `ENetOutgoingCommand *`.

**Call shape [`enet_peer_queue_outgoing_command`](../net.lm2#L9385):**

```lm2
net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

Source: [enet.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-596) · [LMX adapter: net.lm2:9370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9370) · [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:596 (enet: enet_peer_queue_outgoing_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-596) · [LMX adapter: net.lm2:9370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9370)


<a id="method-capi_289a493a5e43989a"></a>
## `enet_peer_receive`

Attempts to dequeue any incoming queued packet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to dequeue packets from |
| `channelID` | `@enet_uint8` | holds the channel ID of the channel the packet was received on success |

**LMX result type:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )
```

**Result:** a pointer to the packet, or NULL if there are no available incoming queued packets

**Call shape [`enet_peer_receive`](../net.lm2#L9399):**

```lm2
net\enet\enet_peer_receive(input_arg1 input_channelID)
```

<a id="worked-capi_289a493a5e43989a"></a>
**LMX example · `enet_peer_receive`**

Save the address returned by `enet_peer_receive` and check it before accessing the data.

```lm2
@net\enet\ENetPacket: address := net\enet\enet_peer_receive(inputENetPeer1 channelID)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [peer.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-230)

Source: [peer.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-224) · [enet.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-583) · [LMX adapter: net.lm2:9390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:583 (enet: enet_peer_receive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-583) · [LMX adapter: net.lm2:9390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9390)


<a id="method-capi_00573c214da3068a"></a>
## `enet_peer_reset`

Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to forcefully disconnect |

```c
ENET_API void enet_peer_reset ( ENetPeer * )
```

**Native result:** `void`.

**Call shape [`enet_peer_reset`](../net.lm2#L9673):**

```lm2
net\enet\enet_peer_reset(input_arg1)
```

**C implementation:** [peer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-382)

Source: [peer.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-376) · [enet.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-587) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:587 (enet: enet_peer_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-587) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)


<a id="method-capi_daaa0ba8bd67a553"></a>
## `enet_peer_reset_queues`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |

```c
extern void enet_peer_reset_queues ( ENetPeer * )
```

**Native result:** `void`.

**Call shape [`enet_peer_reset_queues`](../net.lm2#L9679):**

```lm2
net\enet\enet_peer_reset_queues(input_arg1)
```

**C implementation:** [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

Source: [enet.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-593) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647) · [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:593 (enet: enet_peer_reset_queues)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-593) · [LMX adapter: net.lm2:9647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9647)


<a id="method-capi_f0b12ca441a9b669"></a>
## `enet_peer_send`

Queues a packet to be sent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | destination for the packet |
| `arg2` | `enet_uint8` | channel on which to send |
| `arg3` | `@ENetPacket` | packet to send |

**LMX result type:** `int`.

```c
ENET_API int enet_peer_send ( ENetPeer * , enet_uint8 , ENetPacket * )
```

**Result:** 0 on success
< 0 on failure

**Call shape [`enet_peer_send`](../net.lm2#L9293):**

```lm2
net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Details from the library documentation</summary>

On success, ENet will assume ownership of the packet, and so enet_packet_destroy
should not be called on it thereafter. On failure, the caller still must destroy
the packet on its own as ENet has not queued the packet. The caller can also
check the packet's referenceCount field after sending to check if ENet queued
the packet and thus incremented the referenceCount.

</details>

**C implementation:** [peer.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-107)

Source: [peer.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-92) · [enet.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-582) · [LMX adapter: net.lm2:9282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9282)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:582 (enet: enet_peer_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-582) · [LMX adapter: net.lm2:9282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9282)


<a id="method-capi_58e11d7479c3fa9c"></a>
## `enet_peer_setup_outgoing_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@ENetOutgoingCommand` | Queued outgoing command with packet offsets, sequence numbers and retransmission state. † |

```c
extern void enet_peer_setup_outgoing_command ( ENetPeer * , ENetOutgoingCommand * )
```

**Native result:** `void`.

**Call shape [`enet_peer_setup_outgoing_command`](../net.lm2#L9328):**

```lm2
net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
```

**C implementation:** [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

Source: [enet.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-595) · [LMX adapter: net.lm2:9320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9320) · [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:595 (enet: enet_peer_setup_outgoing_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-595) · [LMX adapter: net.lm2:9320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9320)


<a id="method-capi_4843059d4dc2777a"></a>
## `enet_peer_throttle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `enet_uint32` | Measured round-trip time used to update the peer packet-throttle decision. † |

**LMX result type:** `int`.

```c
extern int enet_peer_throttle ( ENetPeer * , enet_uint32 )
```

**Native result:** `int`.

**Call shape [`enet_peer_throttle`](../net.lm2#L9217):**

```lm2
net\enet\enet_peer_throttle(input_arg1 input_arg2)
```

**C implementation:** [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

Source: [enet.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-592) · [LMX adapter: net.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9209) · [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:592 (enet: enet_peer_throttle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-592) · [LMX adapter: net.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9209)


<a id="method-capi_d8eaace214de8a19"></a>
## `enet_peer_throttle_configure`

Configures throttle parameter for a peer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to configure |
| `arg2` | `enet_uint32` | interval, in milliseconds, over which to measure lowest mean RTT; the default value is ENET_PEER_PACKET_THROTTLE_INTERVAL. |
| `arg3` | `enet_uint32` | rate at which to increase the throttle probability as mean RTT declines |
| `arg4` | `enet_uint32` | rate at which to decrease the throttle probability as mean RTT increases |

```c
ENET_API void enet_peer_throttle_configure ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_throttle_configure`](../net.lm2#L9268):**

```lm2
net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Details from the library documentation</summary>

Unreliable packets are dropped by ENet in response to the varying conditions
of the Internet connection to the peer. The throttle represents a probability
that an unreliable packet should not be dropped and thus sent by ENet to the peer. The lowest mean round trip time from the sending of a reliable packet to the
receipt of its acknowledgement is measured over an amount of time specified by
the interval parameter in milliseconds.

If a measured round trip time happens to
be significantly less than the mean round trip time measured over the interval,
then the throttle probability is increased to allow more traffic by an amount
specified in the acceleration parameter, which is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE
constant.

If a measured round trip time happens to be significantly greater than
the mean round trip time measured over the interval, then the throttle probability
is decreased to limit traffic by an amount specified in the deceleration parameter, which
is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE constant. When the throttle has
a value of ENET_PEER_PACKET_THROTTLE_SCALE, no unreliable packets are dropped by
ENet, and so 100% of all unreliable packets will be sent. When the throttle has a
value of 0, all unreliable packets are dropped by ENet, and so 0% of all unreliable
packets will be sent.

Intermediate values for the throttle represent intermediate
probabilities between 0% and 100% of unreliable packets being sent. The bandwidth
limits of the local and foreign hosts are taken into account to determine a
sensible limit for the throttle probability above which it should not raise even in
the best of conditions.

</details>

**C implementation:** [peer.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-43)

Source: [peer.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-13) · [enet.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-591) · [LMX adapter: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9258)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:591 (enet: enet_peer_throttle_configure)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-591) · [LMX adapter: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9258)


<a id="method-capi_dab361d10782627b"></a>
## `enet_peer_timeout`

Sets the timeout parameters for a peer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | the peer to adjust |
| `arg2` | `enet_uint32` | the timeout limit; defaults to ENET_PEER_TIMEOUT_LIMIT if 0 |
| `arg3` | `enet_uint32` | the timeout minimum; defaults to ENET_PEER_TIMEOUT_MINIMUM if 0 |
| `arg4` | `enet_uint32` | the timeout maximum; defaults to ENET_PEER_TIMEOUT_MAXIMUM if 0 |

```c
ENET_API void enet_peer_timeout ( ENetPeer * , enet_uint32 , enet_uint32 , enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_peer_timeout`](../net.lm2#L9277):**

```lm2
net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
```

<details>
<summary>Details from the library documentation</summary>

The timeout parameter control how and when a peer will timeout from a failure to acknowledge
reliable traffic. Timeout values use an exponential backoff mechanism, where if a reliable
packet is not acknowledge within some multiple of the average RTT plus a variance tolerance,
the timeout will be doubled until it reaches a set limit. If the timeout is thus at this
limit and reliable packets have been sent but not acknowledged within a certain minimum time
period, the peer will be disconnected. Alternatively, if reliable packets have been sent
but not acknowledged for a certain maximum time period, the peer will be disconnected regardless
of the current timeout limit value.

</details>

**C implementation:** [peer.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-492)

Source: [peer.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-474) · [enet.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-586) · [LMX adapter: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9258)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:586 (enet: enet_peer_timeout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-586) · [LMX adapter: net.lm2:9258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9258)


<a id="method-capi_b5516530af5164eb"></a>
## `enet_protocol_command_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enet_uint8` | ENet wire-protocol command code whose encoded size is requested. † |

**LMX result type:** `size_t`.

```c
extern size_t enet_protocol_command_size ( enet_uint8 )
```

**Native result:** `size_t`.

**Call shape [`enet_protocol_command_size`](../net.lm2#L8848):**

```lm2
net\enet\enet_protocol_command_size(input_arg1)
```

<a id="worked-capi_b5516530af5164eb"></a>
**LMX example · `enet_protocol_command_size`**

Compare the result of `enet_protocol_command_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := net\enet\enet_protocol_command_size(inputEnetUint81)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

Source: [enet.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-609) · [LMX adapter: net.lm2:8843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8843) · [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:609 (enet: enet_protocol_command_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-609) · [LMX adapter: net.lm2:8843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8843)


<a id="method-capi_b2897c3dec76974c"></a>
## `enet_range_coder_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Range-coder state holding adaptive probability models and symbols. † |
| `arg2` | `const: @ENetBuffer` | Array of source byte spans containing the packet data to compress. † |
| `arg3` | `size_t` | Number of source buffer spans in the packet. † |
| `arg4` | `size_t` | Declared input byte count; this implementation tests it for nonzero and then follows the individual buffer lengths. † |
| `arg5` | `@enet_uint8` | Destination byte buffer for the range-coded packet. † |
| `arg6` | `size_t` | Maximum number of compressed bytes that fit in the output buffer. † |

**LMX result type:** `size_t`.

```c
ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape [`enet_range_coder_compress`](../net.lm2#L9419):**

```lm2
net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [compress.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-247)

Source: [enet.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-606) · [LMX adapter: net.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9404)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:606 (enet: enet_range_coder_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-606) · [LMX adapter: net.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9404)


<a id="method-capi_dec1cb83e989efbe"></a>
## `enet_range_coder_create`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
ENET_API void * enet_range_coder_create ( void )
```

**Native result:** `void *`.

**Call shape [`enet_range_coder_create`](../net.lm2#L9539):**

```lm2
net\enet\enet_range_coder_create()
```

**C implementation:** [compress.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-49)

Source: [enet.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-604) · [LMX adapter: net.lm2:9534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:604 (enet: enet_range_coder_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-604) · [LMX adapter: net.lm2:9534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9534)


<a id="method-capi_4d9398543313e134"></a>
## `enet_range_coder_decompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Range-coder compression model and working state. † |
| `arg2` | `const: @enet_uint8` | Source encoded/input bytes for this range-coder operation. † |
| `arg3` | `size_t` | Maximum number of input bytes to consume. † |
| `arg4` | `@enet_uint8` | Destination for the produced compressed or decompressed bytes. † |
| `arg5` | `size_t` | Destination buffer capacity in bytes. † |

**LMX result type:** `size_t`.

```c
ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape [`enet_range_coder_decompress`](../net.lm2#L9437):**

```lm2
net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

Source: [enet.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-607) · [LMX adapter: net.lm2:9424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9424) · [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:607 (enet: enet_range_coder_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-607) · [LMX adapter: net.lm2:9424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9424)


<a id="method-capi_b425c33a8661a454"></a>
## `enet_range_coder_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Range-coder compression model and working state. † |

```c
ENET_API void enet_range_coder_destroy ( void * )
```

**Native result:** `void`.

**Call shape [`enet_range_coder_destroy`](../net.lm2#L9561):**

```lm2
net\enet\enet_range_coder_destroy(input_arg1)
```

**C implementation:** [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

Source: [enet.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-605) · [LMX adapter: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9552) · [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:605 (enet: enet_range_coder_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-605) · [LMX adapter: net.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9552)


<a id="method-capi_2b5a0667c6356a64"></a>
## `enet_socket_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@ENetAddress` | Receives the peer, sender or local socket address queried by this operation. † |

**LMX result type:** `ENetSocket`.

```c
ENET_API ENetSocket enet_socket_accept ( ENetSocket , ENetAddress * )
```

**Native result:** `ENetSocket`.

**Call shape [`enet_socket_accept`](../net.lm2#L8937):**

```lm2
net\enet\enet_socket_accept(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-404) · [win32.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-287)

Source: [enet.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-503) · [LMX adapter: net.lm2:8930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8930) · [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-404)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:503 (enet: enet_socket_accept)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-503) · [LMX adapter: net.lm2:8930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8930)


<a id="method-capi_55b4ee12db086ad9"></a>
## `enet_socket_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `const: @ENetAddress` | Local socket address to bind. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape [`enet_socket_bind`](../net.lm2#L8992):**

```lm2
net\enet\enet_socket_bind(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-248) · [win32.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-143)

Source: [enet.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-500) · [LMX adapter: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8985) · [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:500 (enet: enet_socket_bind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-500) · [LMX adapter: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8985)


<a id="method-capi_8bd13727cd9bfd27"></a>
## `enet_socket_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `const: @ENetAddress` | Remote socket address to connect to. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape [`enet_socket_connect`](../net.lm2#L8998):**

```lm2
net\enet\enet_socket_connect(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-385) · [win32.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-268)

Source: [enet.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-504) · [LMX adapter: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8985) · [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:504 (enet: enet_socket_connect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-504) · [LMX adapter: net.lm2:8985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8985)


<a id="method-capi_67d12146cf03a855"></a>
## `enet_socket_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocketType` | Socket communication type, such as stream or datagram. † |

**LMX result type:** `ENetSocket`.

```c
ENET_API ENetSocket enet_socket_create ( ENetSocketType )
```

**Native result:** `ENetSocket`.

**Call shape [`enet_socket_create`](../net.lm2#L8771):**

```lm2
net\enet\enet_socket_create(input_arg1)
```

**C implementation — source variants:** [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-294) · [win32.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-189)

Source: [enet.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-496) · [LMX adapter: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8766) · [enet.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-499) · [LMX adapter: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8766) · [enet.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-496) · [LMX adapter: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8766) · [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:499 (enet: enet_socket_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-499) · [LMX adapter: net.lm2:8766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8766)


<a id="method-capi_459544fb1e50a070"></a>
## `enet_socket_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |

```c
ENET_API void enet_socket_destroy ( ENetSocket )
```

**Native result:** `void`.

**Call shape [`enet_socket_destroy`](../net.lm2#L8780):**

```lm2
net\enet\enet_socket_destroy(input_arg1)
```

**C implementation — source variants:** [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-433) · [win32.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-316)

Source: [enet.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-511) · [LMX adapter: net.lm2:8776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8776) · [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-433)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:511 (enet: enet_socket_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-511) · [LMX adapter: net.lm2:8776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8776)


<a id="method-capi_ce0122f343d445d6"></a>
## `enet_socket_get_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@ENetAddress` | Receives the peer, sender or local socket address queried by this operation. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_get_address ( ENetSocket , ENetAddress * )
```

**Native result:** `int`.

**Call shape [`enet_socket_get_address`](../net.lm2#L8948):**

```lm2
net\enet\enet_socket_get_address(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273) · [win32.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-168)

Source: [enet.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-501) · [LMX adapter: net.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8941) · [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:501 (enet: enet_socket_get_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-501) · [LMX adapter: net.lm2:8941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8941)


<a id="method-capi_8ad77c281a13f935"></a>
## `enet_socket_get_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `ENetSocketOption` | Identifier of the socket option being queried or configured. † |
| `arg3` | `@int` | Destination receiving the selected socket-option value. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_get_option ( ENetSocket , ENetSocketOption , int * )
```

**Native result:** `int`.

**Call shape [`enet_socket_get_option`](../net.lm2#L8901):**

```lm2
net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-362) · [win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-246)

Source: [enet.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-509) · [LMX adapter: net.lm2:8892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8892) · [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:509 (enet: enet_socket_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-509) · [LMX adapter: net.lm2:8892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8892)


<a id="method-capi_09a81d54f42de622"></a>
## `enet_socket_listen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `int` | Requested limit for pending connections on the listening socket. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_listen ( ENetSocket , int )
```

**Native result:** `int`.

**Call shape [`enet_socket_listen`](../net.lm2#L8925):**

```lm2
net\enet\enet_socket_listen(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-288) · [win32.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-183)

Source: [enet.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-502) · [LMX adapter: net.lm2:8918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8918) · [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-288)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:502 (enet: enet_socket_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-502) · [LMX adapter: net.lm2:8918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8918)


<a id="method-capi_bddda9c53cbe1a94"></a>
## `enet_socket_receive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@ENetAddress` | Receives the peer, sender or local socket address queried by this operation. † |
| `arg3` | `@ENetBuffer` | Destination memory for bytes received from the socket; vector forms contain the destination segments. † |
| `arg4` | `size_t` | Number of byte-buffer segments in the supplied buffer array. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_receive ( ENetSocket , ENetAddress * , ENetBuffer * , size_t )
```

**Native result:** `int`.

**Call shape [`enet_socket_receive`](../net.lm2#L8965):**

```lm2
net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-480) · [win32.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-360)

Source: [enet.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-506) · [LMX adapter: net.lm2:8953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8953) · [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:506 (enet: enet_socket_receive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-506) · [LMX adapter: net.lm2:8953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8953)


<a id="method-capi_165657401fb916e2"></a>
## `enet_socket_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `const: @ENetAddress` | Destination address for the outgoing datagram. † |
| `arg3` | `const: @ENetBuffer` | Source bytes to transmit through the socket; vector forms contain the source segments. † |
| `arg4` | `size_t` | Number of byte-buffer segments in the supplied buffer array. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )
```

**Native result:** `int`.

**Call shape [`enet_socket_send`](../net.lm2#L9015):**

```lm2
net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-440) · [win32.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-323)

Source: [enet.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-505) · [LMX adapter: net.lm2:9003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9003) · [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:505 (enet: enet_socket_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-505) · [LMX adapter: net.lm2:9003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9003)


<a id="method-capi_0843378ecce8241f"></a>
## `enet_socket_set_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `ENetSocketOption` | Identifier of the socket option being queried or configured. † |
| `arg3` | `int` | New value for the selected socket option. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_set_option ( ENetSocket , ENetSocketOption , int )
```

**Native result:** `int`.

**Call shape [`enet_socket_set_option`](../net.lm2#L8887):**

```lm2
net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-300) · [win32.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-195)

Source: [enet.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-508) · [LMX adapter: net.lm2:8878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8878) · [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:508 (enet: enet_socket_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-508) · [LMX adapter: net.lm2:8878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8878)


<a id="method-capi_e954a58a9a70648a"></a>
## `enet_socket_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `ENetSocketShutdown` | Which communication direction to disable: receiving, sending or both. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_shutdown ( ENetSocket , ENetSocketShutdown )
```

**Native result:** `int`.

**Call shape [`enet_socket_shutdown`](../net.lm2#L8913):**

```lm2
net\enet\enet_socket_shutdown(input_arg1 input_arg2)
```

**C implementation — source variants:** [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-427) · [win32.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-310)

Source: [enet.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-510) · [LMX adapter: net.lm2:8906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8906) · [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:510 (enet: enet_socket_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-510) · [LMX adapter: net.lm2:8906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8906)


<a id="method-capi_97a47f0b07fdfda4"></a>
## `enet_socket_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@enet_uint32` | Requested socket-readiness bits, updated with the readiness conditions that occurred. † |
| `arg3` | `enet_uint32` | Maximum socket-readiness wait in milliseconds. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_wait ( ENetSocket , enet_uint32 * , enet_uint32 )
```

**Native result:** `int`.

**Call shape [`enet_socket_wait`](../net.lm2#L9029):**

```lm2
net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-536) · [win32.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-416)

Source: [enet.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-507) · [LMX adapter: net.lm2:9020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9020) · [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:507 (enet: enet_socket_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-507) · [LMX adapter: net.lm2:9020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9020)


<a id="method-capi_9b0259f2a5e010de"></a>
## `enet_socketset_select`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Highest socket descriptor considered by the readiness scan. † |
| `arg2` | `@ENetSocketSet` | Socket set to monitor for read/write readiness, updated to the ready subset. † |
| `arg3` | `@ENetSocketSet` | Socket set to monitor for read/write readiness, updated to the ready subset. † |
| `arg4` | `enet_uint32` | Maximum socket-readiness wait in milliseconds. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socketset_select ( ENetSocket , ENetSocketSet * , ENetSocketSet * , enet_uint32 )
```

**Native result:** `int`.

**Call shape [`enet_socketset_select`](../net.lm2#L8980):**

```lm2
net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-525) · [win32.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-405)

Source: [enet.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-512) · [LMX adapter: net.lm2:8970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8970) · [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:512 (enet: enet_socketset_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-512) · [LMX adapter: net.lm2:8970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8970)


<a id="method-capi_ba04ff619bdb43b3"></a>
## `enet_time_get`

Returns the wall-time in milliseconds. Its initial value is unspecified unless otherwise set.

### Arguments

No arguments.

**LMX result type:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_time_get ( void )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_time_get`](../net.lm2#L9521):**

```lm2
net\enet\enet_time_get()
```

<a id="worked-capi_ba04ff619bdb43b3"></a>
**LMX example · `enet_time_get`**

Collect the inputs of `enet_time_get` in one method description.

```lm2
ReadEnetTimeGet:
    return: net\enet\enet_uint32
    run:
        return: net\enet\enet_time_get()
```

Calling `run` yields a `enet_uint32` value that another method of the same input type can receive.

**C implementation — source variants:** [unix.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-84) · [win32.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-52)

Source: [enet.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-486) · [LMX adapter: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9510) · [enet.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-490) · [LMX adapter: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:490 (enet: enet_time_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-490) · [LMX adapter: net.lm2:9510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-9510)


<a id="method-capi_c7933224b6c69530"></a>
## `enet_time_set`

Sets the current wall-time in milliseconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enet_uint32` | New millisecond time value used as the ENet time origin. † |

```c
ENET_API void enet_time_set ( enet_uint32 )
```

**Native result:** `void`.

**Call shape [`enet_time_set`](../net.lm2#L8826):**

```lm2
net\enet\enet_time_set(input_arg1)
```

**C implementation — source variants:** [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-94) · [win32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-58)

Source: [enet.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-491) · [LMX adapter: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8821) · [enet.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-494) · [LMX adapter: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8821) · [enet.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-491) · [LMX adapter: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8821) · [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [C source: enet.h:494 (enet: enet_time_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Finclude%2Fenet%2Fenet.h&lang=en#line-494) · [LMX adapter: net.lm2:8821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-8821)
