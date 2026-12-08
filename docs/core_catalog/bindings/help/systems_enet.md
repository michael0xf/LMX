# systems:enet — method reference

Pinned source version: `v1.3.18`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_19318b3d400c50b3"></a>
## `enet_address_get_host`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@const_ENetAddress` | address used for reverse lookup |
| `hostName` | `@char` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

**LMX result type:** `int`.

```c
ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Attempts to do a reverse lookup of the host field in the address parameter.

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape [`enet_address_get_host`](../net.lm2#L9129):**

```lm2
net\enet\enet_address_get_host(input_address input_hostName input_nameLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-192) · [win32.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-121)

Source: [enet.h:550](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L550) · [enet.h:558](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_get_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)


<a id="method-capi_1eef69c015e6b309"></a>
## `enet_address_get_host_ip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@const_ENetAddress` | address printed |
| `hostName` | `@char` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

**LMX result type:** `int`.

```c
ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Gives the printable form of the IP address specified in the address parameter.

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape [`enet_address_get_host_ip`](../net.lm2#L9138):**

```lm2
net\enet\enet_address_get_host_ip(input_address input_hostName input_nameLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-172) · [win32.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-105)

Source: [enet.h:540](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L540) · [enet.h:548](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_get_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)


<a id="method-capi_d6f0944f0ff4b699"></a>
## `enet_address_set_host`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@ENetAddress` | destination to store resolved address |
| `hostName` | `const_char_ptr` | host name to lookup |

**LMX result type:** `int`.

```c
ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )
```

Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape [`enet_address_set_host`](../net.lm2#L8761):**

```lm2
net\enet\enet_address_set_host(input_address input_hostName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-117) · [win32.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-90)

Source: [enet.h:530](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L530) · [enet.h:538](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_set_host](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)


<a id="method-capi_23884bc6b11fd201"></a>
## `enet_address_set_host_ip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `address` | `@ENetAddress` | destination to store the parsed IP address |
| `hostName` | `const_char_ptr` | IP address to parse |

**LMX result type:** `int`.

```c
ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )
```

Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape [`enet_address_set_host_ip`](../net.lm2#L8770):**

```lm2
net\enet\enet_address_set_host_ip(input_address input_hostName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-104) · [win32.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-64)

Source: [enet.h:520](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L520) · [enet.h:528](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_address_set_host_ip](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)


<a id="method-capi_b3a8b3aa63ccd350"></a>
## `enet_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_ENetBuffer` | Byte-buffer segments whose concatenation is checksummed. † |
| `arg2` | `size_t` | Number of byte-buffer segments in the supplied buffer array. † |

**LMX result type:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_crc32`](../net.lm2#L9174):**

```lm2
net\enet\enet_crc32(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [packet.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-138)

Source: [enet.h:565](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565) · [packet.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/packet.c#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_crc32](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565)


<a id="method-capi_d687bcd92a334e83"></a>
## `enet_deinitialize`

### Arguments

No arguments.

```c
ENET_API void enet_deinitialize ( void )
```

Shuts down ENet globally. Should be called when a program that has initialized ENet exits.

**Native result:** `void`.

**Call shape [`enet_deinitialize`](../net.lm2#L9225):**

```lm2
net\enet\enet_deinitialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [unix.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-73) · [win32.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-38)

Source: [enet.h:470](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L470) · [enet.h:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L474)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_deinitialize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L474)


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

**Call shape [`enet_free`](../net.lm2#L9234):**

```lm2
net\enet\enet_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [callbacks.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-49)

Source: [callbacks.h:22](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L22) · [callbacks.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/callbacks.c#L49)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_free](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L22)


<a id="method-capi_66940a52dc133bf4"></a>
## `enet_host_bandwidth_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to adjust |
| `arg2` | `enet_uint32` | new incoming bandwidth |
| `arg3` | `enet_uint32` | new outgoing bandwidth |

```c
ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )
```

Adjusts the bandwidth limits of a host. the incoming and outgoing bandwidth parameters are identical in function to those specified in enet_host_create().

**Native result:** `void`.

**Call shape [`enet_host_bandwidth_limit`](../net.lm2#L8785):**

```lm2
net\enet\enet_host_bandwidth_limit(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-331)

Source: [host.c:323](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L323) · [enet.h:577](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_bandwidth_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)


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

**Call shape [`enet_host_bandwidth_throttle`](../net.lm2#L9257):**

```lm2
net\enet\enet_host_bandwidth_throttle(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-339)

Source: [enet.h:578](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578) · [host.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L339)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_bandwidth_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578)


<a id="method-capi_4dcc7ce8c879559e"></a>
## `enet_host_broadcast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host on which to broadcast the packet |
| `arg2` | `enet_uint8` | channel on which to broadcast |
| `arg3` | `@ENetPacket` | packet to broadcast |

```c
ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )
```

Queues a packet to be sent to all peers associated with the host.

**Native result:** `void`.

**Call shape [`enet_host_broadcast`](../net.lm2#L8799):**

```lm2
net\enet\enet_host_broadcast(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-272)

Source: [host.c:266](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L266) · [enet.h:573](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_broadcast](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)


<a id="method-capi_031a97569f2c730e"></a>
## `enet_host_channel_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to limit |
| `arg2` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |

```c
ENET_API void enet_host_channel_limit ( ENetHost * , size_t )
```

Limits the maximum allowed channels of future incoming connections.

**Native result:** `void`.

**Call shape [`enet_host_channel_limit`](../net.lm2#L8874):**

```lm2
net\enet\enet_host_channel_limit(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-311)

Source: [host.c:306](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L306) · [enet.h:576](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_channel_limit](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)


<a id="method-capi_9231fb418f86124f"></a>
## `enet_host_check_events`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to check for events |
| `arg2` | `@ENetEvent` | an event structure where event details will be placed if available |

**LMX result type:** `int`.

```c
ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )
```

Checks for any queued events on the host and dispatches one if available.

**Result:** > 0 if an event was dispatched
0 if no events are available
< 0 on failure

**Call shape [`enet_host_check_events`](../net.lm2#L8813):**

```lm2
net\enet\enet_host_check_events(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [protocol.c:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1769)

Source: [protocol.c:1759](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1759) · [enet.h:570](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_check_events](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)


<a id="method-capi_07cc1209f93ed7b7"></a>
## `enet_host_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to enable or disable compression for |
| `arg2` | `@const_ENetCompressor` | callbacks for for the packet compressor; if NULL, then compression is disabled |

```c
ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )
```

Sets the packet compressor the host should use to compress and decompress packets.

**Native result:** `void`.

**Call shape [`enet_host_compress`](../net.lm2#L8861):**

```lm2
net\enet\enet_host_compress(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-295)

Source: [host.c:290](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L290) · [enet.h:574](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)


<a id="method-capi_9c5b94a085865ed4"></a>
## `enet_host_compress_with_range_coder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `host` | `@ENetHost` | host to enable the range coder for |

**LMX result type:** `int`.

```c
ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )
```

Sets the packet compressor the host should use to the default range coder.

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_host_compress_with_range_coder`](../net.lm2#L9280):**

```lm2
net\enet\enet_host_compress_with_range_coder(input_host)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-638)

Source: [compress.c:633](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/compress.c#L633) · [enet.h:575](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_compress_with_range_coder](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)


<a id="method-capi_cc3996afb49ea388"></a>
## `enet_host_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host seeking the connection |
| `arg2` | `@const_ENetAddress` | destination for the connection |
| `arg3` | `size_t` | number of channels to allocate |
| `arg4` | `enet_uint32` | user data supplied to the receiving host |

**LMX result type:** `@ENetPeer`.

```c
ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )
```

Initiates a connection to a foreign host. The peer returned will have not completed the connection until enet_host_service() notifies of an ENET_EVENT_TYPE_CONNECT event for the peer.

**Result:** a peer representing the foreign host on success, NULL on failure

**Call shape [`enet_host_connect`](../net.lm2#L8849):**

```lm2
net\enet\enet_host_connect(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-184)

Source: [host.c:174](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L174) · [enet.h:569](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)


<a id="method-capi_d2bf17e64f0360d4"></a>
## `enet_host_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_ENetAddress` | the address at which other peers may connect to this host.  If NULL, then no peers may connect to the host. |
| `arg2` | `size_t` | the maximum number of peers that should be allocated for the host. |
| `arg3` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |
| `arg4` | `enet_uint32` | downstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |
| `arg5` | `enet_uint32` | upstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |

**LMX result type:** `@ENetHost`.

```c
ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )
```

Creates a host for communicating to peers.

ENet will strategically drop packets on specific sides of a connection between hosts
to ensure the host's bandwidth is not overwhelmed.  The bandwidth parameters also determine
the window size of a connection which limits the amount of reliable packets that may be in transit
at any given time.

**Result:** the host on success and NULL on failure

**Call shape [`enet_host_create`](../net.lm2#L9162):**

```lm2
net\enet\enet_host_create(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-29)

Source: [host.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L13) · [enet.h:567](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)


<a id="method-capi_f2a35b058b676fe3"></a>
## `enet_host_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | pointer to the host to destroy |

```c
ENET_API void enet_host_destroy ( ENetHost * )
```

Destroys the host and all resources associated with it.

**Native result:** `void`.

**Call shape [`enet_host_destroy`](../net.lm2#L9263):**

```lm2
net\enet\enet_host_destroy(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-141)

Source: [host.c:137](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L137) · [enet.h:568](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)


<a id="method-capi_176ee1420728e47a"></a>
## `enet_host_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetHost` | host to flush |

```c
ENET_API void enet_host_flush ( ENetHost * )
```

Sends any queued packets on the host specified to its designated peers.

this function need only be used in circumstances where one wishes to send queued packets earlier than in a call to enet_host_service().

**Native result:** `void`.

**Call shape [`enet_host_flush`](../net.lm2#L9269):**

```lm2
net\enet\enet_host_flush(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [protocol.c:1752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1752)

Source: [protocol.c:1745](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1745) · [enet.h:572](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_flush](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)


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

**Call shape [`enet_host_random`](../net.lm2#L9249):**

```lm2
net\enet\enet_host_random(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [host.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fhost.c&lang=en#line-165)

Source: [enet.h:580](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580) · [host.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/host.c#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_random](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580)


<a id="method-capi_77aa20150b1ea626"></a>
## `enet_host_random_seed`

### Arguments

No arguments.

**LMX result type:** `enet_uint32`.

```c
extern enet_uint32 enet_host_random_seed ( void )
```

**Native result:** `enet_uint32`.

**Call shape [`enet_host_random_seed`](../net.lm2#L9193):**

```lm2
net\enet\enet_host_random_seed()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [unix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-78) · [win32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-46)

Source: [enet.h:579](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_random_seed](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)


<a id="method-capi_3153064a9e075cfd"></a>
## `enet_host_service`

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

Waits for events on the host specified and shuttles packets between the host and its peers.

enet_host_service should be called fairly regularly for adequate performance

**Result:** > 0 if an event occurred within the specified time limit
0 if no event occurred
< 0 on failure

**Call shape [`enet_host_service`](../net.lm2#L8830):**

```lm2
net\enet\enet_host_service(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [protocol.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-1794)

Source: [protocol.c:1780](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1780) · [enet.h:571](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_host_service](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)


<a id="method-capi_0999b4a7787886f9"></a>
## `enet_initialize`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ENET_API int enet_initialize ( void )
```

Initializes ENet globally. Must be called prior to using any functions in ENet.

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_initialize`](../net.lm2#L9209):**

```lm2
net\enet\enet_initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [unix.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-67) · [win32.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-16)

Source: [enet.h:454](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L454) · [enet.h:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L459)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_initialize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L459)


<a id="method-capi_f2b4f130166b8ba7"></a>
## `enet_initialize_with_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `version` | `ENetVersion` | the constant ENET_VERSION should be supplied so ENet knows which version of ENetCallbacks struct to use |
| `inits` | `@const_ENetCallbacks` | user-overridden callbacks where any NULL callbacks will use ENet's defaults |

**LMX result type:** `int`.

```c
ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )
```

Initializes ENet globally and supplies user-overridden callbacks. Must be called prior to using any functions in ENet. Do not use enet_initialize() if you use this variant. Make sure the ENetCallbacks structure is zeroed out so that any additional callbacks added in future versions will be properly ignored.

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_initialize_with_callbacks`](../net.lm2#L8729):**

```lm2
net\enet\enet_initialize_with_callbacks(input_version input_inits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [callbacks.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-11)

Source: [enet.h:461](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L461) · [enet.h:468](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L468)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_initialize_with_callbacks](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L468)


<a id="method-capi_e9f8f3732a9cfb93"></a>
## `enet_linked_version`

### Arguments

No arguments.

**LMX result type:** `ENetVersion`.

```c
ENET_API ENetVersion enet_linked_version ( void )
```

Gives the linked version of the ENet library.

**Result:** the version number

**Call shape [`enet_linked_version`](../net.lm2#L9185):**

```lm2
net\enet\enet_linked_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [callbacks.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-32)

Source: [enet.h:476](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L476) · [enet.h:480](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_linked_version](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L480)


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

**Call shape [`enet_list_clear`](../net.lm2#L9298):**

```lm2
net\enet\enet_list_clear(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [list.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-14)

Source: [list.h:23](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L23) · [list.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L14)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_list_clear](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L23)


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

**Call shape [`enet_list_insert`](../net.lm2#L8543):**

```lm2
net\enet\enet_list_insert(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [list.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-21)

Source: [list.h:25](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L25) · [list.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L21)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_list_insert](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L25)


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

**Call shape [`enet_list_move`](../net.lm2#L8557):**

```lm2
net\enet\enet_list_move(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [list.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-44)

Source: [list.h:27](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L27) · [list.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_list_move](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L27)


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

**Call shape [`enet_list_remove`](../net.lm2#L8312):**

```lm2
net\enet\enet_list_remove(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [list.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-35)

Source: [list.h:26](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L26) · [list.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L35)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_list_remove](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L26)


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

**Call shape [`enet_list_size`](../net.lm2#L9290):**

```lm2
net\enet\enet_list_size(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [list.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Flist.c&lang=en#line-62)

Source: [list.h:29](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L29) · [list.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/list.c#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_list_size](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L29)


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

**Call shape [`enet_malloc`](../net.lm2#L9361):**

```lm2
net\enet\enet_malloc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [callbacks.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcallbacks.c&lang=en#line-38)

Source: [callbacks.h:17](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L17) · [callbacks.h:21](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L21) · [callbacks.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/callbacks.h#L17) · [callbacks.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/callbacks.c#L38)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_malloc](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L21)


<a id="method-capi_fb15a872bee1a47c"></a>
## `enet_packet_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_void_ptr` | initial contents of the packet's data; the packet's data will remain uninitialized if data is NULL. |
| `arg2` | `size_t` | size of the data allocated for this packet |
| `arg3` | `enet_uint32` | flags for this packet as described for the ENetPacket structure. |

**LMX result type:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )
```

Creates a packet that may be sent to a peer.

**Result:** the packet on success, NULL on failure

**Call shape [`enet_packet_create`](../net.lm2#L8746):**

```lm2
net\enet\enet_packet_create(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [packet.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-20)

Source: [packet.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L13) · [enet.h:562](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)


<a id="method-capi_bc4f91bd7cb1a65d"></a>
## `enet_packet_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPacket` | packet to be destroyed |

```c
ENET_API void enet_packet_destroy ( ENetPacket * )
```

Destroys the packet and deallocates its data.

**Native result:** `void`.

**Call shape [`enet_packet_destroy`](../net.lm2#L9308):**

```lm2
net\enet\enet_packet_destroy(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [packet.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-57)

Source: [packet.c:53](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L53) · [enet.h:563](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)


<a id="method-capi_f5b2ccadcaf39144"></a>
## `enet_packet_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPacket` | packet to resize |
| `arg2` | `size_t` | new size for the packet data |

**LMX result type:** `int`.

```c
ENET_API int enet_packet_resize ( ENetPacket * , size_t )
```

Attempts to resize the data in the packet to length specified in the dataLength parameter

**Result:** 0 on success, < 0 on failure

**Call shape [`enet_packet_resize`](../net.lm2#L8888):**

```lm2
net\enet\enet_packet_resize(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [packet.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpacket.c&lang=en#line-77)

Source: [packet.c:70](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L70) · [enet.h:564](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_packet_resize](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)


<a id="method-capi_c325e5a3b04d492e"></a>
## `enet_peer_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )
```

Request a disconnection from a peer. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

**Native result:** `void`.

**Call shape [`enet_peer_disconnect`](../net.lm2#L8912):**

```lm2
net\enet\enet_peer_disconnect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-538)

Source: [peer.c:531](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L531) · [enet.h:588](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)


<a id="method-capi_1950d17151ecb8c9"></a>
## `enet_peer_disconnect_later`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )
```

Request a disconnection from a peer, but only after all queued outgoing packets are sent. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

**Native result:** `void`.

**Call shape [`enet_peer_disconnect_later`](../net.lm2#L8920):**

```lm2
net\enet\enet_peer_disconnect_later(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-592)

Source: [peer.c:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L585) · [enet.h:590](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect_later](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)


<a id="method-capi_6060085453caaf07"></a>
## `enet_peer_disconnect_now`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to disconnect |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )
```

Force an immediate disconnection from a peer. No ENET_EVENT_DISCONNECT event will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.

**Native result:** `void`.

**Call shape [`enet_peer_disconnect_now`](../net.lm2#L8929):**

```lm2
net\enet\enet_peer_disconnect_now(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-507)

Source: [peer.c:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L499) · [enet.h:589](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_disconnect_now](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)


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

**Call shape [`enet_peer_dispatch_incoming_reliable_commands`](../net.lm2#L8991):**

```lm2
net\enet\enet_peer_dispatch_incoming_reliable_commands(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-808)

Source: [enet.h:600](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600) · [peer.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L808)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_dispatch_incoming_reliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600)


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

**Call shape [`enet_peer_dispatch_incoming_unreliable_commands`](../net.lm2#L8998):**

```lm2
net\enet\enet_peer_dispatch_incoming_unreliable_commands(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-725)

Source: [enet.h:599](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599) · [peer.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L725)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_dispatch_incoming_unreliable_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599)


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

**Call shape [`enet_peer_has_outgoing_commands`](../net.lm2#L9318):**

```lm2
net\enet\enet_peer_has_outgoing_commands(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-575)

Source: [enet.h:594](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594) · [peer.c:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_has_outgoing_commands](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594)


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

**Call shape [`enet_peer_on_connect`](../net.lm2#L9326):**

```lm2
net\enet\enet_peer_on_connect(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-353)

Source: [enet.h:601](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601) · [peer.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_on_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601)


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

**Call shape [`enet_peer_on_disconnect`](../net.lm2#L9331):**

```lm2
net\enet\enet_peer_on_disconnect(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-365)

Source: [enet.h:602](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602) · [peer.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L365)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_on_disconnect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602)


<a id="method-capi_5c9e4bc633700f75"></a>
## `enet_peer_ping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | destination for the ping request |

```c
ENET_API void enet_peer_ping ( ENetPeer * )
```

Sends a ping request to a peer. ping requests factor into the mean round trip time as designated by the roundTripTime field in the ENetPeer structure. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.

**Native result:** `void`.

**Call shape [`enet_peer_ping`](../net.lm2#L9339):**

```lm2
net\enet\enet_peer_ping(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-446)

Source: [peer.c:438](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L438) · [enet.h:584](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_ping](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)


<a id="method-capi_3c4113e5ab3f07b0"></a>
## `enet_peer_ping_interval`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | the peer to adjust |
| `arg2` | `enet_uint32` | the interval at which to send pings; defaults to ENET_PEER_PING_INTERVAL if 0 |

```c
ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )
```

Sets the interval at which pings will be sent to a peer.

Pings are used both to monitor the liveness of the connection and also to dynamically
adjust the throttle during periods of low traffic so that the throttle has reasonable
responsiveness during traffic spikes.

**Native result:** `void`.

**Call shape [`enet_peer_ping_interval`](../net.lm2#L8936):**

```lm2
net\enet\enet_peer_ping_interval(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-469)

Source: [peer.c:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L459) · [enet.h:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_ping_interval](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)


<a id="method-capi_eb73d3dd42a634a3"></a>
## `enet_peer_queue_acknowledgement`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@const_ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `enet_uint16` | Transmission timestamp from the received command, echoed in its acknowledgement. † |

**LMX result type:** `@ENetAcknowledgement`.

```c
extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )
```

**Native result:** `ENetAcknowledgement *`.

**Call shape [`enet_peer_queue_acknowledgement`](../net.lm2#L9043):**

```lm2
net\enet\enet_peer_queue_acknowledgement(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-605)

Source: [enet.h:598](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598) · [peer.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L605)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_acknowledgement](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598)


<a id="method-capi_7160313a754e0c09"></a>
## `enet_peer_queue_incoming_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@const_ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `const_void_ptr` | Received packet payload bytes to associate with the queued command. † |
| `arg4` | `size_t` | Length or extent of the data referenced by `data`. † |
| `arg5` | `enet_uint32` | Packet flags describing the reliability/fragment handling of the received data. † |
| `arg6` | `enet_uint32` | Number of fragments belonging to the incoming command/packet. † |

**LMX result type:** `@ENetIncomingCommand`.

```c
extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )
```

**Native result:** `ENetIncomingCommand *`.

**Call shape [`enet_peer_queue_incoming_command`](../net.lm2#L9029):**

```lm2
net\enet\enet_peer_queue_incoming_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-847)

Source: [enet.h:597](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597) · [peer.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L847)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_incoming_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597)


<a id="method-capi_28692119266604f9"></a>
## `enet_peer_queue_outgoing_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics. † |
| `arg2` | `@const_ENetProtocol` | Wire-protocol command header and command-specific fields being queued or acknowledged. † |
| `arg3` | `@ENetPacket` | Packet containing the payload referenced by this outgoing command. † |
| `arg4` | `enet_uint32` | Byte offset of this command fragment within the packet payload. † |
| `arg5` | `enet_uint16` | Number of packet payload bytes assigned to this command fragment. † |

**LMX result type:** `@ENetOutgoingCommand`.

```c
extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )
```

**Native result:** `ENetOutgoingCommand *`.

**Call shape [`enet_peer_queue_outgoing_command`](../net.lm2#L9061):**

```lm2
net\enet\enet_peer_queue_outgoing_command(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-706)

Source: [enet.h:596](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596) · [peer.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L706)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_queue_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596)


<a id="method-capi_289a493a5e43989a"></a>
## `enet_peer_receive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to dequeue packets from |
| `channelID` | `@enet_uint8` | holds the channel ID of the channel the packet was received on success |

**LMX result type:** `@ENetPacket`.

```c
ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )
```

Attempts to dequeue any incoming queued packet.

**Result:** a pointer to the packet, or NULL if there are no available incoming queued packets

**Call shape [`enet_peer_receive`](../net.lm2#L9075):**

```lm2
net\enet\enet_peer_receive(input_arg1 input_channelID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-230)

Source: [peer.c:224](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L224) · [enet.h:583](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_receive](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)


<a id="method-capi_00573c214da3068a"></a>
## `enet_peer_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@ENetPeer` | peer to forcefully disconnect |

```c
ENET_API void enet_peer_reset ( ENetPeer * )
```

Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.

**Native result:** `void`.

**Call shape [`enet_peer_reset`](../net.lm2#L9346):**

```lm2
net\enet\enet_peer_reset(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-382)

Source: [peer.c:376](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L376) · [enet.h:587](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_reset](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)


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

**Call shape [`enet_peer_reset_queues`](../net.lm2#L9351):**

```lm2
net\enet\enet_peer_reset_queues(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-316)

Source: [enet.h:593](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593) · [peer.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L316)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_reset_queues](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593)


<a id="method-capi_f0b12ca441a9b669"></a>
## `enet_peer_send`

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

Queues a packet to be sent.

On success, ENet will assume ownership of the packet, and so enet_packet_destroy
should not be called on it thereafter. On failure, the caller still must destroy
the packet on its own as ENet has not queued the packet. The caller can also
check the packet's referenceCount field after sending to check if ENet queued
the packet and thus incremented the referenceCount.

**Result:** 0 on success
< 0 on failure

**Call shape [`enet_peer_send`](../net.lm2#L8978):**

```lm2
net\enet\enet_peer_send(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-107)

Source: [peer.c:92](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L92) · [enet.h:582](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_send](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)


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

**Call shape [`enet_peer_setup_outgoing_command`](../net.lm2#L9009):**

```lm2
net\enet\enet_peer_setup_outgoing_command(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-637)

Source: [enet.h:595](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595) · [peer.c:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L637)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_setup_outgoing_command](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595)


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

**Call shape [`enet_peer_throttle`](../net.lm2#L8900):**

```lm2
net\enet\enet_peer_throttle(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-62)

Source: [enet.h:592](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592) · [peer.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/peer.c#L62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_throttle](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592)


<a id="method-capi_d8eaace214de8a19"></a>
## `enet_peer_throttle_configure`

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

Configures throttle parameter for a peer.

Unreliable packets are dropped by ENet in response to the varying conditions
of the Internet connection to the peer.  The throttle represents a probability
that an unreliable packet should not be dropped and thus sent by ENet to the peer.
The lowest mean round trip time from the sending of a reliable packet to the
receipt of its acknowledgement is measured over an amount of time specified by
the interval parameter in milliseconds.  If a measured round trip time happens to
be significantly less than the mean round trip time measured over the interval,
then the throttle probability is increased to allow more traffic by an amount
specified in the acceleration parameter, which is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE
constant.  If a measured round trip time happens to be significantly greater than
the mean round trip time measured over the interval, then the throttle probability
is decreased to limit traffic by an amount specified in the deceleration parameter, which
is a ratio to the ENET_PEER_PACKET_THROTTLE_SCALE constant.  When the throttle has
a value of ENET_PEER_PACKET_THROTTLE_SCALE, no unreliable packets are dropped by
ENet, and so 100% of all unreliable packets will be sent.  When the throttle has a
value of 0, all unreliable packets are dropped by ENet, and so 0% of all unreliable
packets will be sent.  Intermediate values for the throttle represent intermediate
probabilities between 0% and 100% of unreliable packets being sent.  The bandwidth
limits of the local and foreign hosts are taken into account to determine a
sensible limit for the throttle probability above which it should not raise even in
the best of conditions.

**Native result:** `void`.

**Call shape [`enet_peer_throttle_configure`](../net.lm2#L8953):**

```lm2
net\enet\enet_peer_throttle_configure(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-43)

Source: [peer.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L13) · [enet.h:591](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_throttle_configure](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)


<a id="method-capi_dab361d10782627b"></a>
## `enet_peer_timeout`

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

Sets the timeout parameters for a peer.

The timeout parameter control how and when a peer will timeout from a failure to acknowledge
reliable traffic. Timeout values use an exponential backoff mechanism, where if a reliable
packet is not acknowledge within some multiple of the average RTT plus a variance tolerance,
the timeout will be doubled until it reaches a set limit. If the timeout is thus at this
limit and reliable packets have been sent but not acknowledged within a certain minimum time
period, the peer will be disconnected. Alternatively, if reliable packets have been sent
but not acknowledged for a certain maximum time period, the peer will be disconnected regardless
of the current timeout limit value.

**Native result:** `void`.

**Call shape [`enet_peer_timeout`](../net.lm2#L8962):**

```lm2
net\enet\enet_peer_timeout(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [peer.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fpeer.c&lang=en#line-492)

Source: [peer.c:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L474) · [enet.h:586](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_peer_timeout](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)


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

**Call shape [`enet_protocol_command_size`](../net.lm2#L8531):**

```lm2
net\enet\enet_protocol_command_size(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [protocol.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fprotocol.c&lang=en#line-30)

Source: [enet.h:609](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609) · [protocol.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/protocol.c#L30)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_protocol_command_size](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609)


<a id="method-capi_b2897c3dec76974c"></a>
## `enet_range_coder_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Range-coder state holding adaptive probability models and symbols. † |
| `arg2` | `@const_ENetBuffer` | Array of source byte spans containing the packet data to compress. † |
| `arg3` | `size_t` | Number of source buffer spans in the packet. † |
| `arg4` | `size_t` | Declared input byte count; this implementation tests it for nonzero and then follows the individual buffer lengths. † |
| `arg5` | `@enet_uint8` | Destination byte buffer for the range-coded packet. † |
| `arg6` | `size_t` | Maximum number of compressed bytes that fit in the output buffer. † |

**LMX result type:** `size_t`.

```c
ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape [`enet_range_coder_compress`](../net.lm2#L9095):**

```lm2
net\enet\enet_range_coder_compress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-247)

Source: [enet.h:606](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_compress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)


<a id="method-capi_dec1cb83e989efbe"></a>
## `enet_range_coder_create`

### Arguments

No arguments.

**LMX result type:** `@`.

```c
ENET_API void * enet_range_coder_create ( void )
```

**Native result:** `void *`.

**Call shape [`enet_range_coder_create`](../net.lm2#L9217):**

```lm2
net\enet\enet_range_coder_create()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [compress.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-49)

Source: [enet.h:604](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)


<a id="method-capi_4d9398543313e134"></a>
## `enet_range_coder_decompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Range-coder compression model and working state. † |
| `arg2` | `@const_enet_uint8` | Source encoded/input bytes for this range-coder operation. † |
| `arg3` | `size_t` | Maximum number of input bytes to consume. † |
| `arg4` | `@enet_uint8` | Destination for the produced compressed or decompressed bytes. † |
| `arg5` | `size_t` | Destination buffer capacity in bytes. † |

**LMX result type:** `size_t`.

```c
ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape [`enet_range_coder_decompress`](../net.lm2#L9113):**

```lm2
net\enet\enet_range_coder_decompress(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-499)

Source: [enet.h:607](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607) · [compress.c:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L499)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_decompress](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607)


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

**Call shape [`enet_range_coder_destroy`](../net.lm2#L9239):**

```lm2
net\enet\enet_range_coder_destroy(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [compress.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fcompress.c&lang=en#line-59)

Source: [enet.h:605](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605) · [compress.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/compress.c#L59)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_range_coder_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605)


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

**Call shape [`enet_socket_accept`](../net.lm2#L8621):**

```lm2
net\enet\enet_socket_accept(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-404) · [win32.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-287)

Source: [enet.h:503](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503) · [unix.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L404)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_accept](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503)


<a id="method-capi_55b4ee12db086ad9"></a>
## `enet_socket_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@const_ENetAddress` | Local socket address to bind. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape [`enet_socket_bind`](../net.lm2#L8676):**

```lm2
net\enet\enet_socket_bind(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-248) · [win32.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-143)

Source: [enet.h:500](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500) · [unix.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_bind](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500)


<a id="method-capi_8bd13727cd9bfd27"></a>
## `enet_socket_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@const_ENetAddress` | Remote socket address to connect to. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape [`enet_socket_connect`](../net.lm2#L8682):**

```lm2
net\enet\enet_socket_connect(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-385) · [win32.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-268)

Source: [enet.h:504](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504) · [unix.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_connect](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504)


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

**Call shape [`enet_socket_create`](../net.lm2#L8402):**

```lm2
net\enet\enet_socket_create(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-294) · [win32.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-189)

Source: [enet.h:496](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L496) · [enet.h:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499) · [enet.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L496) · [unix.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_create](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499)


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

**Call shape [`enet_socket_destroy`](../net.lm2#L8411):**

```lm2
net\enet\enet_socket_destroy(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-433) · [win32.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-316)

Source: [enet.h:511](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511) · [unix.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L433)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_destroy](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511)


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

**Call shape [`enet_socket_get_address`](../net.lm2#L8632):**

```lm2
net\enet\enet_socket_get_address(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-273) · [win32.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-168)

Source: [enet.h:501](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501) · [unix.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L273)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_get_address](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501)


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

**Call shape [`enet_socket_get_option`](../net.lm2#L8585):**

```lm2
net\enet\enet_socket_get_option(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-362) · [win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-246)

Source: [enet.h:509](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509) · [unix.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_get_option](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509)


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

**Call shape [`enet_socket_listen`](../net.lm2#L8609):**

```lm2
net\enet\enet_socket_listen(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-288) · [win32.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-183)

Source: [enet.h:502](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502) · [unix.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L288)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_listen](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502)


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

**Call shape [`enet_socket_receive`](../net.lm2#L8648):**

```lm2
net\enet\enet_socket_receive(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-480) · [win32.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-360)

Source: [enet.h:506](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506) · [unix.c:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_receive](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506)


<a id="method-capi_165657401fb916e2"></a>
## `enet_socket_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Socket descriptor on which the network operation is performed. † |
| `arg2` | `@const_ENetAddress` | Destination address for the outgoing datagram. † |
| `arg3` | `@const_ENetBuffer` | Source bytes to transmit through the socket; vector forms contain the source segments. † |
| `arg4` | `size_t` | Number of byte-buffer segments in the supplied buffer array. † |

**LMX result type:** `int`.

```c
ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )
```

**Native result:** `int`.

**Call shape [`enet_socket_send`](../net.lm2#L8698):**

```lm2
net\enet\enet_socket_send(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-440) · [win32.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-323)

Source: [enet.h:505](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505) · [unix.c:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_send](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505)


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

**Call shape [`enet_socket_set_option`](../net.lm2#L8571):**

```lm2
net\enet\enet_socket_set_option(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-300) · [win32.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-195)

Source: [enet.h:508](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508) · [unix.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_set_option](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508)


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

**Call shape [`enet_socket_shutdown`](../net.lm2#L8597):**

```lm2
net\enet\enet_socket_shutdown(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-427) · [win32.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-310)

Source: [enet.h:510](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510) · [unix.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_shutdown](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510)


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

**Call shape [`enet_socket_wait`](../net.lm2#L8712):**

```lm2
net\enet\enet_socket_wait(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-536) · [win32.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-416)

Source: [enet.h:507](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507) · [unix.c:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socket_wait](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507)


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

**Call shape [`enet_socketset_select`](../net.lm2#L8664):**

```lm2
net\enet\enet_socketset_select(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-525) · [win32.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-405)

Source: [enet.h:512](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512) · [unix.c:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_socketset_select](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512)


<a id="method-capi_ba04ff619bdb43b3"></a>
## `enet_time_get`

### Arguments

No arguments.

**LMX result type:** `enet_uint32`.

```c
ENET_API enet_uint32 enet_time_get ( void )
```

Returns the wall-time in milliseconds. Its initial value is unspecified unless otherwise set.

**Native result:** `enet_uint32`.

**Call shape [`enet_time_get`](../net.lm2#L9199):**

```lm2
net\enet\enet_time_get()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [unix.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-84) · [win32.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-52)

Source: [enet.h:486](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L486) · [enet.h:490](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L490)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_time_get](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L490)


<a id="method-capi_c7933224b6c69530"></a>
## `enet_time_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enet_uint32` | New millisecond time value used as the ENet time origin. † |

```c
ENET_API void enet_time_set ( enet_uint32 )
```

Sets the current wall-time in milliseconds.

**Native result:** `void`.

**Call shape [`enet_time_set`](../net.lm2#L8511):**

```lm2
net\enet\enet_time_set(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [unix.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Funix.c&lang=en#line-94) · [win32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fenet%2Fwin32.c&lang=en#line-58)

Source: [enet.h:491](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L491) · [enet.h:494](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L494) · [enet.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/include/enet/enet.h#L491) · [unix.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/enet/unix.c#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: User Datagram Protocol](https://en.wikipedia.org/wiki/User_Datagram_Protocol) · [Wikipedia: Reliable User Datagram Protocol](https://en.wikipedia.org/wiki/Reliable_User_Datagram_Protocol) · [Repository: enet: enet_time_set](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L494)
