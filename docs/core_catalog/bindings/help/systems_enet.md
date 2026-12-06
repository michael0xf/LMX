# systems:enet — method reference

Pinned source version: `v1.3.18`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_19318b3d400c50b3"></a>
## `enet_address_get_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `const ENetAddress *` | address used for reverse lookup |
| `hostName` | `char *` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

```c
ENET_API int enet_address_get_host ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Attempts to do a reverse lookup of the host field in the address parameter.

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape:**

```lm2
net\enet\enet_address_get_host(address := input_address; hostName := input_hostName; nameLength := input_nameLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:550](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L550) · [enet.h:558](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L558)


<a id="method-capi_1eef69c015e6b309"></a>
## `enet_address_get_host_ip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `const ENetAddress *` | address printed |
| `hostName` | `char *` | destination for name, must not be NULL |
| `nameLength` | `size_t` | maximum length of hostName. |

```c
ENET_API int enet_address_get_host_ip ( const ENetAddress * address , char * hostName , size_t nameLength )
```

Gives the printable form of the IP address specified in the address parameter.

**Result:** the null-terminated name of the host in hostName on success
0 on success
< 0 on failure

**Call shape:**

```lm2
net\enet\enet_address_get_host_ip(address := input_address; hostName := input_hostName; nameLength := input_nameLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:540](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L540) · [enet.h:548](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L548)


<a id="method-capi_d6f0944f0ff4b699"></a>
## `enet_address_set_host`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `ENetAddress *` | destination to store resolved address |
| `hostName` | `const char *` | host name to lookup |

```c
ENET_API int enet_address_set_host ( ENetAddress * address , const char * hostName )
```

Attempts to resolve the host named by the parameter hostName and sets the host field in the address parameter if successful.

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape:**

```lm2
net\enet\enet_address_set_host(address := input_address; hostName := input_hostName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:530](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L530) · [enet.h:538](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L538)


<a id="method-capi_23884bc6b11fd201"></a>
## `enet_address_set_host_ip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `address` | `ENetAddress *` | destination to store the parsed IP address |
| `hostName` | `const char *` | IP address to parse |

```c
ENET_API int enet_address_set_host_ip ( ENetAddress * address , const char * hostName )
```

Attempts to parse the printable form of the IP address in the parameter hostName and sets the host field in the address parameter if successful.

**Result:** 0 on success
< 0 on failure
the address of the given hostName in address on success

**Call shape:**

```lm2
net\enet\enet_address_set_host_ip(address := input_address; hostName := input_hostName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:520](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L520) · [enet.h:528](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L528)


<a id="method-capi_b3a8b3aa63ccd350"></a>
## `enet_crc32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const ENetBuffer *` | Parameter of the source C declaration. |
| `arg2` | `size_t` | Parameter of the source C declaration. |

```c
ENET_API enet_uint32 enet_crc32 ( const ENetBuffer * , size_t )
```

**Native result:** `enet_uint32`.

**Call shape:**

```lm2
net\enet\enet_crc32(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:565](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L565)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d687bcd92a334e83"></a>
## `enet_deinitialize`

### Arguments

No arguments.

```c
ENET_API void enet_deinitialize ( void )
```

Shuts down ENet globally. Should be called when a program that has initialized ENet exits.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_deinitialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:470](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L470) · [enet.h:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L474)


<a id="method-capi_d538aad89a218910"></a>
## `enet_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |

```c
extern void enet_free ( void * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_free(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [callbacks.h:22](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_66940a52dc133bf4"></a>
## `enet_host_bandwidth_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to adjust |
| `arg2` | `enet_uint32` | new incoming bandwidth |
| `arg3` | `enet_uint32` | new outgoing bandwidth |

```c
ENET_API void enet_host_bandwidth_limit ( ENetHost * , enet_uint32 , enet_uint32 )
```

Adjusts the bandwidth limits of a host. the incoming and outgoing bandwidth parameters are identical in function to those specified in enet_host_create().

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_bandwidth_limit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:323](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L323) · [enet.h:577](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L577)


<a id="method-capi_cfc8bbf50881d96e"></a>
## `enet_host_bandwidth_throttle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | Parameter of the source C declaration. |

```c
extern void enet_host_bandwidth_throttle ( ENetHost * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_bandwidth_throttle(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:578](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L578)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4dcc7ce8c879559e"></a>
## `enet_host_broadcast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host on which to broadcast the packet |
| `arg2` | `enet_uint8` | channel on which to broadcast |
| `arg3` | `ENetPacket *` | packet to broadcast |

```c
ENET_API void enet_host_broadcast ( ENetHost * , enet_uint8 , ENetPacket * )
```

Queues a packet to be sent to all peers associated with the host.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_broadcast(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:266](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L266) · [enet.h:573](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L573)


<a id="method-capi_031a97569f2c730e"></a>
## `enet_host_channel_limit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to limit |
| `arg2` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |

```c
ENET_API void enet_host_channel_limit ( ENetHost * , size_t )
```

Limits the maximum allowed channels of future incoming connections.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_channel_limit(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:306](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L306) · [enet.h:576](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L576)


<a id="method-capi_9231fb418f86124f"></a>
## `enet_host_check_events`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to check for events |
| `arg2` | `ENetEvent *` | an event structure where event details will be placed if available |

```c
ENET_API int enet_host_check_events ( ENetHost * , ENetEvent * )
```

Checks for any queued events on the host and dispatches one if available.

**Result:** > 0 if an event was dispatched
0 if no events are available
< 0 on failure

**Call shape:**

```lm2
net\enet\enet_host_check_events(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [protocol.c:1759](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1759) · [enet.h:570](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L570)


<a id="method-capi_07cc1209f93ed7b7"></a>
## `enet_host_compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to enable or disable compression for |
| `arg2` | `const ENetCompressor *` | callbacks for for the packet compressor; if NULL, then compression is disabled |

```c
ENET_API void enet_host_compress ( ENetHost * , const ENetCompressor * )
```

Sets the packet compressor the host should use to compress and decompress packets.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_compress(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:290](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L290) · [enet.h:574](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L574)


<a id="method-capi_9c5b94a085865ed4"></a>
## `enet_host_compress_with_range_coder`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `host` | `ENetHost *` | host to enable the range coder for |

```c
ENET_API int enet_host_compress_with_range_coder ( ENetHost * host )
```

Sets the packet compressor the host should use to the default range coder.

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
net\enet\enet_host_compress_with_range_coder(host := input_host)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [compress.c:633](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/compress.c#L633) · [enet.h:575](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L575)


<a id="method-capi_cc3996afb49ea388"></a>
## `enet_host_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host seeking the connection |
| `arg2` | `const ENetAddress *` | destination for the connection |
| `arg3` | `size_t` | number of channels to allocate |
| `arg4` | `enet_uint32` | user data supplied to the receiving host |

```c
ENET_API ENetPeer * enet_host_connect ( ENetHost * , const ENetAddress * , size_t , enet_uint32 )
```

Initiates a connection to a foreign host. The peer returned will have not completed the connection until enet_host_service() notifies of an ENET_EVENT_TYPE_CONNECT event for the peer.

**Result:** a peer representing the foreign host on success, NULL on failure

**Call shape:**

```lm2
net\enet\enet_host_connect(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:174](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L174) · [enet.h:569](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L569)


<a id="method-capi_d2bf17e64f0360d4"></a>
## `enet_host_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const ENetAddress *` | the address at which other peers may connect to this host.  If NULL, then no peers may connect to the host. |
| `arg2` | `size_t` | the maximum number of peers that should be allocated for the host. |
| `arg3` | `size_t` | the maximum number of channels allowed; if 0, then this is equivalent to ENET_PROTOCOL_MAXIMUM_CHANNEL_COUNT |
| `arg4` | `enet_uint32` | downstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |
| `arg5` | `enet_uint32` | upstream bandwidth of the host in bytes/second; if 0, ENet will assume unlimited bandwidth. |

```c
ENET_API ENetHost * enet_host_create ( const ENetAddress * , size_t , size_t , enet_uint32 , enet_uint32 )
```

Creates a host for communicating to peers.

ENet will strategically drop packets on specific sides of a connection between hosts
to ensure the host's bandwidth is not overwhelmed.  The bandwidth parameters also determine
the window size of a connection which limits the amount of reliable packets that may be in transit
at any given time.

**Result:** the host on success and NULL on failure

**Call shape:**

```lm2
net\enet\enet_host_create(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L13) · [enet.h:567](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L567)


<a id="method-capi_f2a35b058b676fe3"></a>
## `enet_host_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | pointer to the host to destroy |

```c
ENET_API void enet_host_destroy ( ENetHost * )
```

Destroys the host and all resources associated with it.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_destroy(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [host.c:137](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/host.c#L137) · [enet.h:568](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L568)


<a id="method-capi_176ee1420728e47a"></a>
## `enet_host_flush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to flush |

```c
ENET_API void enet_host_flush ( ENetHost * )
```

Sends any queued packets on the host specified to its designated peers.

this function need only be used in circumstances where one wishes to send queued packets earlier than in a call to enet_host_service().

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_host_flush(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [protocol.c:1745](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1745) · [enet.h:572](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L572)


<a id="method-capi_f654efcba3a07e3f"></a>
## `enet_host_random`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | Parameter of the source C declaration. |

```c
extern enet_uint32 enet_host_random ( ENetHost * )
```

**Native result:** `enet_uint32`.

**Call shape:**

```lm2
net\enet\enet_host_random(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:580](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L580)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77aa20150b1ea626"></a>
## `enet_host_random_seed`

### Arguments

No arguments.

```c
extern enet_uint32 enet_host_random_seed ( void )
```

**Native result:** `enet_uint32`.

**Call shape:**

```lm2
net\enet\enet_host_random_seed()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:579](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L579)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3153064a9e075cfd"></a>
## `enet_host_service`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetHost *` | host to service |
| `arg2` | `ENetEvent *` | an event structure where event details will be placed if one occurs if event == NULL then no events will be delivered |
| `arg3` | `enet_uint32` | number of milliseconds that ENet should wait for events |

```c
ENET_API int enet_host_service ( ENetHost * , ENetEvent * , enet_uint32 )
```

Waits for events on the host specified and shuttles packets between the host and its peers.

enet_host_service should be called fairly regularly for adequate performance

**Result:** > 0 if an event occurred within the specified time limit
0 if no event occurred
< 0 on failure

**Call shape:**

```lm2
net\enet\enet_host_service(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [protocol.c:1780](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/protocol.c#L1780) · [enet.h:571](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L571)


<a id="method-capi_0999b4a7787886f9"></a>
## `enet_initialize`

### Arguments

No arguments.

```c
ENET_API int enet_initialize ( void )
```

Initializes ENet globally. Must be called prior to using any functions in ENet.

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
net\enet\enet_initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:454](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L454) · [enet.h:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L459)


<a id="method-capi_f2b4f130166b8ba7"></a>
## `enet_initialize_with_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `version` | `ENetVersion` | the constant ENET_VERSION should be supplied so ENet knows which version of ENetCallbacks struct to use |
| `inits` | `const ENetCallbacks *` | user-overridden callbacks where any NULL callbacks will use ENet's defaults |

```c
ENET_API int enet_initialize_with_callbacks ( ENetVersion version , const ENetCallbacks * inits )
```

Initializes ENet globally and supplies user-overridden callbacks. Must be called prior to using any functions in ENet. Do not use enet_initialize() if you use this variant. Make sure the ENetCallbacks structure is zeroed out so that any additional callbacks added in future versions will be properly ignored.

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
net\enet\enet_initialize_with_callbacks(version := input_version; inits := input_inits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:461](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L461) · [enet.h:468](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L468)


<a id="method-capi_e9f8f3732a9cfb93"></a>
## `enet_linked_version`

### Arguments

No arguments.

```c
ENET_API ENetVersion enet_linked_version ( void )
```

Gives the linked version of the ENet library.

**Result:** the version number

**Call shape:**

```lm2
net\enet\enet_linked_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:476](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L476) · [enet.h:480](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L480)


<a id="method-capi_d53b4e0c569f3d19"></a>
## `enet_list_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetList *` | Parameter of the source C declaration. |

```c
extern void enet_list_clear ( ENetList * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_list_clear(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [list.h:23](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4023ab55bfbac26"></a>
## `enet_list_insert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | Parameter of the source C declaration. |
| `arg2` | `void *` | Parameter of the source C declaration. |

```c
extern ENetListIterator enet_list_insert ( ENetListIterator , void * )
```

**Native result:** `ENetListIterator`.

**Call shape:**

```lm2
net\enet\enet_list_insert(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [list.h:25](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12239a8a449f4f6a"></a>
## `enet_list_move`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | Parameter of the source C declaration. |
| `arg2` | `void *` | Parameter of the source C declaration. |
| `arg3` | `void *` | Parameter of the source C declaration. |

```c
extern ENetListIterator enet_list_move ( ENetListIterator , void * , void * )
```

**Native result:** `ENetListIterator`.

**Call shape:**

```lm2
net\enet\enet_list_move(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [list.h:27](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a378d1f975619f59"></a>
## `enet_list_remove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetListIterator` | Parameter of the source C declaration. |

```c
extern void * enet_list_remove ( ENetListIterator )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\enet\enet_list_remove(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [list.h:26](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c035c48814806b1"></a>
## `enet_list_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetList *` | Parameter of the source C declaration. |

```c
extern size_t enet_list_size ( ENetList * )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\enet\enet_list_size(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [list.h:29](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/list.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6934a297d9649cfd"></a>
## `enet_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `size_t` | Parameter of the source C declaration. |

```c
extern void * enet_malloc ( size_t )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\enet\enet_malloc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [callbacks.h:17](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L17) · [callbacks.h:21](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/callbacks.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb15a872bee1a47c"></a>
## `enet_packet_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const void *` | initial contents of the packet's data; the packet's data will remain uninitialized if data is NULL. |
| `arg2` | `size_t` | size of the data allocated for this packet |
| `arg3` | `enet_uint32` | flags for this packet as described for the ENetPacket structure. |

```c
ENET_API ENetPacket * enet_packet_create ( const void * , size_t , enet_uint32 )
```

Creates a packet that may be sent to a peer.

**Result:** the packet on success, NULL on failure

**Call shape:**

```lm2
net\enet\enet_packet_create(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [packet.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L13) · [enet.h:562](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L562)


<a id="method-capi_bc4f91bd7cb1a65d"></a>
## `enet_packet_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPacket *` | packet to be destroyed |

```c
ENET_API void enet_packet_destroy ( ENetPacket * )
```

Destroys the packet and deallocates its data.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_packet_destroy(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [packet.c:53](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L53) · [enet.h:563](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L563)


<a id="method-capi_f5b2ccadcaf39144"></a>
## `enet_packet_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPacket *` | packet to resize |
| `arg2` | `size_t` | new size for the packet data |

```c
ENET_API int enet_packet_resize ( ENetPacket * , size_t )
```

Attempts to resize the data in the packet to length specified in the dataLength parameter

**Result:** 0 on success, < 0 on failure

**Call shape:**

```lm2
net\enet\enet_packet_resize(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [packet.c:70](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/packet.c#L70) · [enet.h:564](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L564)


<a id="method-capi_c325e5a3b04d492e"></a>
## `enet_peer_disconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect ( ENetPeer * , enet_uint32 )
```

Request a disconnection from a peer. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_disconnect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:531](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L531) · [enet.h:588](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L588)


<a id="method-capi_1950d17151ecb8c9"></a>
## `enet_peer_disconnect_later`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to request a disconnection |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_later ( ENetPeer * , enet_uint32 )
```

Request a disconnection from a peer, but only after all queued outgoing packets are sent. An ENET_EVENT_DISCONNECT event will be generated by enet_host_service() once the disconnection is complete.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_disconnect_later(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L585) · [enet.h:590](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L590)


<a id="method-capi_6060085453caaf07"></a>
## `enet_peer_disconnect_now`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to disconnect |
| `arg2` | `enet_uint32` | data describing the disconnection |

```c
ENET_API void enet_peer_disconnect_now ( ENetPeer * , enet_uint32 )
```

Force an immediate disconnection from a peer. No ENET_EVENT_DISCONNECT event will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_disconnect_now(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L499) · [enet.h:589](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L589)


<a id="method-capi_7dc1e2c6dd57cb4c"></a>
## `enet_peer_dispatch_incoming_reliable_commands`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `ENetChannel *` | Parameter of the source C declaration. |
| `arg3` | `ENetIncomingCommand *` | Parameter of the source C declaration. |

```c
extern void enet_peer_dispatch_incoming_reliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_dispatch_incoming_reliable_commands(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:600](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_121daf251e11445c"></a>
## `enet_peer_dispatch_incoming_unreliable_commands`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `ENetChannel *` | Parameter of the source C declaration. |
| `arg3` | `ENetIncomingCommand *` | Parameter of the source C declaration. |

```c
extern void enet_peer_dispatch_incoming_unreliable_commands ( ENetPeer * , ENetChannel * , ENetIncomingCommand * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_dispatch_incoming_unreliable_commands(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:599](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ae0330c30d19e1f"></a>
## `enet_peer_has_outgoing_commands`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |

```c
extern int enet_peer_has_outgoing_commands ( ENetPeer * )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_peer_has_outgoing_commands(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:594](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L594)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41efd8f67f308ac1"></a>
## `enet_peer_on_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |

```c
extern void enet_peer_on_connect ( ENetPeer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_on_connect(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:601](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L601)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59b59a7f1d84b768"></a>
## `enet_peer_on_disconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |

```c
extern void enet_peer_on_disconnect ( ENetPeer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_on_disconnect(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:602](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L602)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c9e4bc633700f75"></a>
## `enet_peer_ping`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | destination for the ping request |

```c
ENET_API void enet_peer_ping ( ENetPeer * )
```

Sends a ping request to a peer. ping requests factor into the mean round trip time as designated by the roundTripTime field in the ENetPeer structure. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_ping(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:438](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L438) · [enet.h:584](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L584)


<a id="method-capi_3c4113e5ab3f07b0"></a>
## `enet_peer_ping_interval`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | the peer to adjust |
| `arg2` | `enet_uint32` | the interval at which to send pings; defaults to ENET_PEER_PING_INTERVAL if 0 |

```c
ENET_API void enet_peer_ping_interval ( ENetPeer * , enet_uint32 )
```

Sets the interval at which pings will be sent to a peer.

Pings are used both to monitor the liveness of the connection and also to dynamically
adjust the throttle during periods of low traffic so that the throttle has reasonable
responsiveness during traffic spikes.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_ping_interval(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:459](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L459) · [enet.h:585](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L585)


<a id="method-capi_eb73d3dd42a634a3"></a>
## `enet_peer_queue_acknowledgement`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `const ENetProtocol *` | Parameter of the source C declaration. |
| `arg3` | `enet_uint16` | Parameter of the source C declaration. |

```c
extern ENetAcknowledgement * enet_peer_queue_acknowledgement ( ENetPeer * , const ENetProtocol * , enet_uint16 )
```

**Native result:** `ENetAcknowledgement *`.

**Call shape:**

```lm2
net\enet\enet_peer_queue_acknowledgement(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:598](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7160313a754e0c09"></a>
## `enet_peer_queue_incoming_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `const ENetProtocol *` | Parameter of the source C declaration. |
| `arg3` | `const void *` | Parameter of the source C declaration. |
| `arg4` | `size_t` | Parameter of the source C declaration. |
| `arg5` | `enet_uint32` | Parameter of the source C declaration. |
| `arg6` | `enet_uint32` | Parameter of the source C declaration. |

```c
extern ENetIncomingCommand * enet_peer_queue_incoming_command ( ENetPeer * , const ENetProtocol * , const void * , size_t , enet_uint32 , enet_uint32 )
```

**Native result:** `ENetIncomingCommand *`.

**Call shape:**

```lm2
net\enet\enet_peer_queue_incoming_command(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:597](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L597)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28692119266604f9"></a>
## `enet_peer_queue_outgoing_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `const ENetProtocol *` | Parameter of the source C declaration. |
| `arg3` | `ENetPacket *` | Parameter of the source C declaration. |
| `arg4` | `enet_uint32` | Parameter of the source C declaration. |
| `arg5` | `enet_uint16` | Parameter of the source C declaration. |

```c
extern ENetOutgoingCommand * enet_peer_queue_outgoing_command ( ENetPeer * , const ENetProtocol * , ENetPacket * , enet_uint32 , enet_uint16 )
```

**Native result:** `ENetOutgoingCommand *`.

**Call shape:**

```lm2
net\enet\enet_peer_queue_outgoing_command(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:596](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_289a493a5e43989a"></a>
## `enet_peer_receive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to dequeue packets from |
| `channelID` | `enet_uint8 *` | holds the channel ID of the channel the packet was received on success |

```c
ENET_API ENetPacket * enet_peer_receive ( ENetPeer * , enet_uint8 * channelID )
```

Attempts to dequeue any incoming queued packet.

**Result:** a pointer to the packet, or NULL if there are no available incoming queued packets

**Call shape:**

```lm2
net\enet\enet_peer_receive(arg1 := input_arg1; channelID := input_channelID)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:224](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L224) · [enet.h:583](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L583)


<a id="method-capi_00573c214da3068a"></a>
## `enet_peer_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to forcefully disconnect |

```c
ENET_API void enet_peer_reset ( ENetPeer * )
```

Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_reset(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:376](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L376) · [enet.h:587](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L587)


<a id="method-capi_daaa0ba8bd67a553"></a>
## `enet_peer_reset_queues`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |

```c
extern void enet_peer_reset_queues ( ENetPeer * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_reset_queues(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:593](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L593)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0b12ca441a9b669"></a>
## `enet_peer_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | destination for the packet |
| `arg2` | `enet_uint8` | channel on which to send |
| `arg3` | `ENetPacket *` | packet to send |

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

**Call shape:**

```lm2
net\enet\enet_peer_send(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:92](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L92) · [enet.h:582](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L582)


<a id="method-capi_58e11d7479c3fa9c"></a>
## `enet_peer_setup_outgoing_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `ENetOutgoingCommand *` | Parameter of the source C declaration. |

```c
extern void enet_peer_setup_outgoing_command ( ENetPeer * , ENetOutgoingCommand * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_peer_setup_outgoing_command(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:595](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4843059d4dc2777a"></a>
## `enet_peer_throttle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | Parameter of the source C declaration. |
| `arg2` | `enet_uint32` | Parameter of the source C declaration. |

```c
extern int enet_peer_throttle ( ENetPeer * , enet_uint32 )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_peer_throttle(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:592](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L592)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8eaace214de8a19"></a>
## `enet_peer_throttle_configure`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | peer to configure |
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

**Call shape:**

```lm2
net\enet\enet_peer_throttle_configure(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:13](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L13) · [enet.h:591](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L591)


<a id="method-capi_dab361d10782627b"></a>
## `enet_peer_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetPeer *` | the peer to adjust |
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

**Call shape:**

```lm2
net\enet\enet_peer_timeout(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [peer.c:474](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/peer.c#L474) · [enet.h:586](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L586)


<a id="method-capi_b5516530af5164eb"></a>
## `enet_protocol_command_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `enet_uint8` | Parameter of the source C declaration. |

```c
extern size_t enet_protocol_command_size ( enet_uint8 )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\enet\enet_protocol_command_size(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:609](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L609)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2897c3dec76974c"></a>
## `enet_range_coder_compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |
| `arg2` | `const ENetBuffer *` | Parameter of the source C declaration. |
| `arg3` | `size_t` | Parameter of the source C declaration. |
| `arg4` | `size_t` | Parameter of the source C declaration. |
| `arg5` | `enet_uint8 *` | Parameter of the source C declaration. |
| `arg6` | `size_t` | Parameter of the source C declaration. |

```c
ENET_API size_t enet_range_coder_compress ( void * , const ENetBuffer * , size_t , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\enet\enet_range_coder_compress(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:606](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L606)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dec1cb83e989efbe"></a>
## `enet_range_coder_create`

### Arguments

No arguments.

```c
ENET_API void * enet_range_coder_create ( void )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\enet\enet_range_coder_create()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:604](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L604)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d9398543313e134"></a>
## `enet_range_coder_decompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |
| `arg2` | `const enet_uint8 *` | Parameter of the source C declaration. |
| `arg3` | `size_t` | Parameter of the source C declaration. |
| `arg4` | `enet_uint8 *` | Parameter of the source C declaration. |
| `arg5` | `size_t` | Parameter of the source C declaration. |

```c
ENET_API size_t enet_range_coder_decompress ( void * , const enet_uint8 * , size_t , enet_uint8 * , size_t )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\enet\enet_range_coder_decompress(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:607](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L607)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b425c33a8661a454"></a>
## `enet_range_coder_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `void *` | Parameter of the source C declaration. |

```c
ENET_API void enet_range_coder_destroy ( void * )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_range_coder_destroy(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:605](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L605)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b5a0667c6356a64"></a>
## `enet_socket_accept`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetAddress *` | Parameter of the source C declaration. |

```c
ENET_API ENetSocket enet_socket_accept ( ENetSocket , ENetAddress * )
```

**Native result:** `ENetSocket`.

**Call shape:**

```lm2
net\enet\enet_socket_accept(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:503](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L503)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55b4ee12db086ad9"></a>
## `enet_socket_bind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `const ENetAddress *` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_bind ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_bind(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:500](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8bd13727cd9bfd27"></a>
## `enet_socket_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `const ENetAddress *` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_connect ( ENetSocket , const ENetAddress * )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_connect(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:504](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67d12146cf03a855"></a>
## `enet_socket_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocketType` | Parameter of the source C declaration. |

```c
ENET_API ENetSocket enet_socket_create ( ENetSocketType )
```

**Native result:** `ENetSocket`.

**Call shape:**

```lm2
net\enet\enet_socket_create(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:496](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L496) · [enet.h:499](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L499)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_459544fb1e50a070"></a>
## `enet_socket_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |

```c
ENET_API void enet_socket_destroy ( ENetSocket )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_socket_destroy(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:511](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ce0122f343d445d6"></a>
## `enet_socket_get_address`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetAddress *` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_get_address ( ENetSocket , ENetAddress * )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_get_address(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:501](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L501)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ad77c281a13f935"></a>
## `enet_socket_get_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetSocketOption` | Parameter of the source C declaration. |
| `arg3` | `int *` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_get_option ( ENetSocket , ENetSocketOption , int * )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_get_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:509](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09a81d54f42de622"></a>
## `enet_socket_listen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_listen ( ENetSocket , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_listen(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:502](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bddda9c53cbe1a94"></a>
## `enet_socket_receive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetAddress *` | Parameter of the source C declaration. |
| `arg3` | `ENetBuffer *` | Parameter of the source C declaration. |
| `arg4` | `size_t` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_receive ( ENetSocket , ENetAddress * , ENetBuffer * , size_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_receive(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:506](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_165657401fb916e2"></a>
## `enet_socket_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `const ENetAddress *` | Parameter of the source C declaration. |
| `arg3` | `const ENetBuffer *` | Parameter of the source C declaration. |
| `arg4` | `size_t` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_send ( ENetSocket , const ENetAddress * , const ENetBuffer * , size_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_send(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:505](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L505)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0843378ecce8241f"></a>
## `enet_socket_set_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetSocketOption` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_set_option ( ENetSocket , ENetSocketOption , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_set_option(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:508](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e954a58a9a70648a"></a>
## `enet_socket_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetSocketShutdown` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_shutdown ( ENetSocket , ENetSocketShutdown )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_shutdown(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:510](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97a47f0b07fdfda4"></a>
## `enet_socket_wait`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `enet_uint32 *` | Parameter of the source C declaration. |
| `arg3` | `enet_uint32` | Parameter of the source C declaration. |

```c
ENET_API int enet_socket_wait ( ENetSocket , enet_uint32 * , enet_uint32 )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socket_wait(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:507](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L507)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b0259f2a5e010de"></a>
## `enet_socketset_select`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `ENetSocket` | Parameter of the source C declaration. |
| `arg2` | `ENetSocketSet *` | Parameter of the source C declaration. |
| `arg3` | `ENetSocketSet *` | Parameter of the source C declaration. |
| `arg4` | `enet_uint32` | Parameter of the source C declaration. |

```c
ENET_API int enet_socketset_select ( ENetSocket , ENetSocketSet * , ENetSocketSet * , enet_uint32 )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\enet\enet_socketset_select(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:512](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L512)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba04ff619bdb43b3"></a>
## `enet_time_get`

### Arguments

No arguments.

```c
ENET_API enet_uint32 enet_time_get ( void )
```

Returns the wall-time in milliseconds. Its initial value is unspecified unless otherwise set.

**Native result:** `enet_uint32`.

**Call shape:**

```lm2
net\enet\enet_time_get()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [enet.h:486](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L486) · [enet.h:490](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L490)


<a id="method-capi_c7933224b6c69530"></a>
## `enet_time_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `enet_uint32` | Parameter of the source C declaration. |

```c
ENET_API void enet_time_set ( enet_uint32 )
```

Sets the current wall-time in milliseconds.

**Native result:** `void`.

**Call shape:**

```lm2
net\enet\enet_time_set(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [enet.h:491](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L491) · [enet.h:494](https://github.com/lsalzman/enet/blob/2662c0de09e36f2a2030ccc2c528a3e4c9e8138a/include/enet/enet.h#L494)
