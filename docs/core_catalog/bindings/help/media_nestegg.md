# media:nestegg — method reference

Pinned source version: `767aab25013acefbdcc6d68a2a7a2c9081303e3f`. License: ISC.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_bf627c39be5dfc64"></a>
## `nestegg_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | #nestegg context to be freed.  @see nestegg_init |

```c
void nestegg_destroy ( nestegg * context )
```

Destroy a nestegg context and free associated memory.

**Native result:** `void`.

**Call shape [`nestegg_destroy`](../video.lm2#L3047):**

```lm2
video\nestegg\nestegg_destroy(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2755)

Source: [nestegg.h:231](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L231) · [nestegg.h:233](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_destroy](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)


<a id="method-capi_bf4e76c6c116bd73"></a>
## `nestegg_duration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `duration` | `@uint64_t` | Storage for the queried duration. |

**LMX result type:** `int`.

```c
int nestegg_duration ( nestegg * context , uint64_t * duration )
```

Query the duration of the media stream in nanoseconds.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_duration`](../video.lm2#L2704):**

```lm2
video\nestegg\nestegg_duration(input_context input_duration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2765)

Source: [nestegg.h:235](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L235) · [nestegg.h:240](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)


<a id="method-capi_143237ad0fb250a4"></a>
## `nestegg_free_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | #nestegg_packet to be freed. @see nestegg_read_packet |

```c
void nestegg_free_packet ( nestegg_packet * packet )
```

Destroy a nestegg_packet and free associated memory.

**Native result:** `void`.

**Call shape [`nestegg_free_packet`](../video.lm2#L3080):**

```lm2
video\nestegg\nestegg_free_packet(input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3761)

Source: [nestegg.h:421](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L421) · [nestegg.h:423](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_free_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)


<a id="method-capi_9d7e3bfa6b458193"></a>
## `nestegg_get_cue_point`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `cluster_num` | `uint` | Zero-based cluster number; order they appear in cues. |
| `max_offset` | `int64_t` | Optional maximum offset to be read. Set -1 to ignore. |
| `start_pos` | `@int64_t` | Starting offset of the cluster. -1 means non-existant. |
| `end_pos` | `@int64_t` | Starting offset of the cluster. -1 means non-existant or final cluster. |
| `tstamp` | `@uint64_t` | Starting timestamp of the cluster. |

**LMX result type:** `int`.

```c
int nestegg_get_cue_point ( nestegg * context , unsigned int cluster_num , int64_t max_offset , int64_t * start_pos , int64_t * end_pos , uint64_t * tstamp )
```

Query the start and end offset for a particular cluster.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_get_cue_point`](../video.lm2#L2821):**

```lm2
video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2803)

Source: [nestegg.h:258](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L258) · [nestegg.h:268](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_get_cue_point](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)


<a id="method-capi_17acc50677033048"></a>
## `nestegg_has_cues`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |

**LMX result type:** `int`.

```c
int nestegg_has_cues ( nestegg * context )
```

Query the presence of cues.

**Result:** 0 The media has no cues.
1 The media has cues.

**Call shape [`nestegg_has_cues`](../video.lm2#L3031):**

```lm2
video\nestegg\nestegg_has_cues(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3953)

Source: [nestegg.h:548](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L548) · [nestegg.h:552](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_has_cues](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)


<a id="method-capi_e5ab1d9446f52ebb"></a>
## `nestegg_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@@nestegg` | Storage for the new nestegg context.  @see nestegg_destroy |
| `io` | `nestegg_io` | User supplied IO context. |
| `callback` | `nestegg_log` | Optional logging callback function pointer.  May be NULL. |
| `max_offset` | `int64_t` | Optional maximum offset to be read. Set -1 to ignore. |

**LMX result type:** `int`.

```c
int nestegg_init ( nestegg * * context , nestegg_io io , nestegg_log callback , int64_t max_offset )
```

Initialize a nestegg context. During initialization the parser will read forward in the stream processing all elements until the first block of media is reached. All track metadata has been processed at this point.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_init`](../video.lm2#L2959):**

```lm2
video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2675)

Source: [nestegg.h:220](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L220) · [nestegg.h:229](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_init](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)


<a id="method-capi_b8c46b23489e6e1d"></a>
## `nestegg_offset_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `offset` | `uint64_t` | Absolute offset in bytes. |

**LMX result type:** `int`.

```c
int nestegg_offset_seek ( nestegg * context , uint64_t offset )
```

Seek to `offset.` Stream will seek directly to offset. Must be used to seek to the start of a cluster; the parser will not be able to understand other offsets.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_offset_seek`](../video.lm2#L2780):**

```lm2
video\nestegg\nestegg_offset_seek(input_context input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2869)

Source: [nestegg.h:272](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L272) · [nestegg.h:279](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_offset_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)


<a id="method-capi_9def6d9d2205e8dc"></a>
## `nestegg_packet_additional_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `id` | `uint` | Codec specific identifer. For VP8, use 1 to get a VP8 encoded frame containing an alpha channel in its Y plane. |
| `data` | `@@uchar` | Storage for the queried data pointer. The data is owned by the #nestegg_packet packet. |
| `length` | `@size_t` | Storage for the queried data size. |

**LMX result type:** `int`.

```c
int nestegg_packet_additional_data ( nestegg_packet * packet , unsigned int id , unsigned char * * data , size_t * length )
```

Get a pointer to additional data with identifier `id` of additional packet data. If `id` isn't present in the packet, returns -1.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_additional_data`](../video.lm2#L2642):**

```lm2
video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3854)

Source: [nestegg.h:472](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L472) · [nestegg.h:482](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_additional_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)


<a id="method-capi_4c74fcf8cb812ce7"></a>
## `nestegg_packet_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `count` | `@uint` | Storage for the queried chunk count. |

**LMX result type:** `int`.

```c
int nestegg_packet_count ( nestegg_packet * packet , unsigned int * count )
```

Query the number of data chunks contained in `packet.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_count`](../video.lm2#L2581):**

```lm2
video\nestegg\nestegg_packet_count(input_packet input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3829)

Source: [nestegg.h:454](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L454) · [nestegg.h:459](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)


<a id="method-capi_737b85f7fb38af76"></a>
## `nestegg_packet_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `item` | `uint` | Zero based chunk item number. |
| `data` | `@@uchar` | Storage for the queried data pointer. The data is owned by the #nestegg_packet packet. |
| `length` | `@size_t` | Storage for the queried data size. |

**LMX result type:** `int`.

```c
int nestegg_packet_data ( nestegg_packet * packet , unsigned int item , unsigned char * * data , size_t * length )
```

Get a pointer to chunk number `item` of packet data.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_data`](../video.lm2#L2660):**

```lm2
video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3836)

Source: [nestegg.h:461](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L461) · [nestegg.h:469](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)


<a id="method-capi_d49d119ea0ff5c8e"></a>
## `nestegg_packet_discard_padding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `discard_padding` | `@int64_t` | pointer to store discard padding in. |

**LMX result type:** `int`.

```c
int nestegg_packet_discard_padding ( nestegg_packet * packet , int64_t * discard_padding )
```

Returns discard_padding for given packet

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_discard_padding`](../video.lm2#L2539):**

```lm2
video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3804)

Source: [nestegg.h:485](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L485) · [nestegg.h:490](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_discard_padding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)


<a id="method-capi_78230c810cfe533b"></a>
## `nestegg_packet_duration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `duration` | `@uint64_t` | Storage for the queried duration in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_packet_duration ( nestegg_packet * packet , uint64_t * duration )
```

Query the duration in nanoseconds of `packet.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_duration`](../video.lm2#L2608):**

```lm2
video\nestegg\nestegg_packet_duration(input_packet input_duration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3795)

Source: [nestegg.h:447](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L447) · [nestegg.h:452](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)


<a id="method-capi_fb7e74564808676f"></a>
## `nestegg_packet_encryption`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_encryption ( nestegg_packet * packet )
```

Query if a packet is encrypted.

**Result:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE No signal byte, encryption
information not read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED Encrypted bit not
set, encryption information not read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED Encrypted bit set,
encryption infomation read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Partitioned bit set,
encryption and parition information read from packet.
-1 Error.

**Call shape [`nestegg_packet_encryption`](../video.lm2#L3063):**

```lm2
video\nestegg\nestegg_packet_encryption(input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3875)

Source: [nestegg.h:493](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L493) · [nestegg.h:504](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_encryption](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)


<a id="method-capi_2a6d5f4302b3a832"></a>
## `nestegg_packet_end_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `end_offset` | `@int64_t` | Storage for the queried offset. |

**LMX result type:** `int`.

```c
int nestegg_packet_end_offset ( nestegg_packet * packet , int64_t * end_offset )
```

Query the logical stream position after a packet has been fully read. For SimpleBlock packets this is the end of the block; for BlockGroup packets this is the end of the entire group including any BlockDuration, ReferenceBlock, and BlockAdditions elements.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_end_offset`](../video.lm2#L2554):**

```lm2
video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3822)

Source: [nestegg.h:538](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L538) · [nestegg.h:546](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_end_offset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)


<a id="method-capi_f1fc0486dabc6791"></a>
## `nestegg_packet_has_keyframe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_has_keyframe ( nestegg_packet * packet )
```

Query the keyframe status for a given packet.

**Result:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE   Packet contains no keyframes.
#NESTEGG_PACKET_HAS_KEYFRAME_TRUE    Packet contains keyframes.
#NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Unknown packet keyframe content.
-1 Error.

**Call shape [`nestegg_packet_has_keyframe`](../video.lm2#L3071):**

```lm2
video\nestegg\nestegg_packet_has_keyframe(input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3775)

Source: [nestegg.h:425](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L425) · [nestegg.h:431](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_has_keyframe](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)


<a id="method-capi_c4695af0858ffc8b"></a>
## `nestegg_packet_iv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `iv` | `const_uchar_ptr_ptr` | Storage for queried iv. |
| `length` | `@size_t` | Length of returned iv, may be 0. The data is owned by the #nestegg_packet packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_iv ( nestegg_packet * packet , unsigned char const * * iv , size_t * length )
```

Query the IV for an encrypted packet. Expects a packet from an encrypted track, and will return error if given a packet that has no signal btye.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_iv`](../video.lm2#L2508):**

```lm2
video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3900)

Source: [nestegg.h:506](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L506) · [nestegg.h:515](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_iv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)


<a id="method-capi_8d69ba33acb9ce16"></a>
## `nestegg_packet_offsets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `partition_offsets` | `const_uint32_t_ptr_ptr` | Storage for queried offsets. |
| `num_offsets` | `@uint8_t` | Length of returned offsets, may be 0. The data is owned by the #nestegg_packet packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_offsets ( nestegg_packet * packet , uint32_t const * * partition_offsets , uint8_t * num_offsets )
```

Query the packet for offsets.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_offsets`](../video.lm2#L2525):**

```lm2
video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3924)

Source: [nestegg.h:518](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L518) · [nestegg.h:526](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_offsets](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)


<a id="method-capi_423ff4390deb92b0"></a>
## `nestegg_packet_reference_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `reference_block` | `@int64_t` | pointer to store reference block in. |

**LMX result type:** `int`.

```c
int nestegg_packet_reference_block ( nestegg_packet * packet , int64_t * reference_block )
```

Returns reference_block given packet

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_reference_block`](../video.lm2#L2567):**

```lm2
video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3813)

Source: [nestegg.h:530](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L530) · [nestegg.h:535](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_reference_block](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)


<a id="method-capi_e53b4d7e411647eb"></a>
## `nestegg_packet_track`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `track` | `@uint` | Storage for the queried zero based track index. |

**LMX result type:** `int`.

```c
int nestegg_packet_track ( nestegg_packet * packet , unsigned int * track )
```

Query the track number of `packet.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_track`](../video.lm2#L2594):**

```lm2
video\nestegg\nestegg_packet_track(input_packet input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3781)

Source: [nestegg.h:433](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L433) · [nestegg.h:438](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_track](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)


<a id="method-capi_7340c45ae49c9152"></a>
## `nestegg_packet_tstamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `tstamp` | `@uint64_t` | Storage for the queried timestamp in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_packet_tstamp ( nestegg_packet * packet , uint64_t * tstamp )
```

Query the timestamp in nanoseconds of `packet.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_tstamp`](../video.lm2#L2621):**

```lm2
video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3788)

Source: [nestegg.h:440](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L440) · [nestegg.h:445](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_packet_tstamp](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)


<a id="method-capi_84009f994768b882"></a>
## `nestegg_read_last_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `packet` | `@@nestegg_packet` | Storage for the returned nestegg_packet. |

**LMX result type:** `int`.

```c
int nestegg_read_last_packet ( nestegg * context , unsigned int track , nestegg_packet * * packet )
```

Read the last packet for a track without affecting current parser state.

**Result:** 0       Success.
-1      Error.

**Call shape [`nestegg_read_last_packet`](../video.lm2#L2869):**

```lm2
video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3684)

Source: [nestegg.h:403](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L403) · [nestegg.h:409](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_last_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)


<a id="method-capi_18b563ab2e1eae7f"></a>
## `nestegg_read_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Context returned by #nestegg_init. |
| `packet` | `@@nestegg_packet` | Storage for the returned nestegg_packet. |

**LMX result type:** `int`.

```c
int nestegg_read_packet ( nestegg * context , nestegg_packet * * packet )
```

Read a packet of media data. A packet consists of one or more chunks of data associated with a single track. nestegg_read_packet should be called in a loop while the return value is 1 to drive the stream parser forward. @see nestegg_free_packet

**Result:** 1 Additional packets may be read in subsequent calls.
0 End of stream.
-1 Error.

**Call shape [`nestegg_read_packet`](../video.lm2#L2676):**

```lm2
video\nestegg\nestegg_read_packet(input_context input_packet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3444)

Source: [nestegg.h:392](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L392) · [nestegg.h:401](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)


<a id="method-capi_e6da36f56a9a2c5a"></a>
## `nestegg_read_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |

**LMX result type:** `int`.

```c
int nestegg_read_reset ( nestegg * context )
```

Reset parser state to the last valid state before nestegg_read_packet failed.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_read_reset`](../video.lm2#L3038):**

```lm2
video\nestegg\nestegg_read_reset(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3437)

Source: [nestegg.h:386](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L386) · [nestegg.h:390](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_reset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)


<a id="method-capi_2aefd2c70e0dc63b"></a>
## `nestegg_read_total_frames_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `frames_out` | `@uint64_t` | Storage for the returned total frames count. |

**LMX result type:** `int`.

```c
int nestegg_read_total_frames_count ( nestegg * context , uint64_t * frames_out )
```

Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!

**Result:** 0         Success.
-1        Error.

**Call shape [`nestegg_read_total_frames_count`](../video.lm2#L2718):**

```lm2
video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-4235)

Source: [nestegg.h:413](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L413) · [nestegg.h:419](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_read_total_frames_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)


<a id="method-capi_66f52b7e9b1664f1"></a>
## `nestegg_sniff_mkv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_uchar_ptr` | A buffer containing the beginning of a media file. |
| `length` | `size_t` | The size of the buffer. |

**LMX result type:** `int`.

```c
int nestegg_sniff_mkv ( unsigned char const * buffer , size_t length )
```

Try to determine if the buffer looks like the beginning of a Mkv file.

**Result:** 0 The file is not a Mkv file.
1 The file is a Mkv Mkv.

**Call shape [`nestegg_sniff_mkv`](../video.lm2#L2483):**

```lm2
video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3981)

Source: [nestegg.h:561](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L561) · [nestegg.h:566](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_sniff_mkv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)


<a id="method-capi_10edd758cdb5fa82"></a>
## `nestegg_sniff_webm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_uchar_ptr` | A buffer containing the beginning of a media file. |
| `length` | `size_t` | The size of the buffer. |

**LMX result type:** `int`.

```c
int nestegg_sniff_webm ( unsigned char const * buffer , size_t length )
```

Try to determine if the buffer looks like the beginning of a WebM file.

**Result:** 0 The file is not a WebM file.
1 The file is a WebM file.

**Call shape [`nestegg_sniff_webm`](../video.lm2#L2491):**

```lm2
video\nestegg\nestegg_sniff_webm(input_buffer input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3976)

Source: [nestegg.h:554](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L554) · [nestegg.h:559](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_sniff_webm](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)


<a id="method-capi_0d9c77ab854a72e4"></a>
## `nestegg_track_audio_params`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `params` | `@nestegg_audio_params` | Storage for the queried audio parameters. |

**LMX result type:** `int`.

```c
int nestegg_track_audio_params ( nestegg * context , unsigned int track , nestegg_audio_params * params )
```

Query the audio parameters specified by `track.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_audio_params`](../video.lm2#L2837):**

```lm2
video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3280)

Source: [nestegg.h:345](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L345) · [nestegg.h:351](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_audio_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)


<a id="method-capi_0026c79e2638eb9e"></a>
## `nestegg_track_codec_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `item` | `uint` | Zero based chunk item number. |
| `data` | `@@uchar` | Storage for the queried data pointer. The data is owned by the #nestegg context. |
| `length` | `@size_t` | Storage for the queried data size. |

**LMX result type:** `int`.

```c
int nestegg_track_codec_data ( nestegg * context , unsigned int track , unsigned int item , unsigned char * * data , size_t * length )
```

Get a pointer to chunk number `item` of codec initialization data for track.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_codec_data`](../video.lm2#L2940):**

```lm2
video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3065)

Source: [nestegg.h:323](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L323) · [nestegg.h:333](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)


<a id="method-capi_671b2b4e6b37e393"></a>
## `nestegg_track_codec_data_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `count` | `@uint` | Storage for the queried chunk count. |

**LMX result type:** `int`.

```c
int nestegg_track_codec_data_count ( nestegg * context , unsigned int track , unsigned int * count )
```

Query the number of codec initialization chunks for `track.` Each chunk of data should be passed to the codec initialization functions in the order returned.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_codec_data_count`](../video.lm2#L2886):**

```lm2
video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3013)

Source: [nestegg.h:312](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L312) · [nestegg.h:320](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_data_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)


<a id="method-capi_78dc994acee1cd41"></a>
## `nestegg_track_codec_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_codec_id ( nestegg * context , unsigned int track )
```

Query the codec ID specified by `track.`

**Result:** #NESTEGG_CODEC_VP8     Track codec is VP8.
#NESTEGG_CODEC_VP9     Track codec is VP9.
#NESTEGG_CODEC_AV1     Track codec is AV1.
#NESTEGG_CODEC_VORBIS  Track codec is Vorbis.
#NESTEGG_CODEC_OPUS    Track codec is Opus.
#NESTEGG_CODEC_UNKNOWN Track codec is unknown.
-1 Error.

**Call shape [`nestegg_track_codec_id`](../video.lm2#L2747):**

```lm2
video\nestegg\nestegg_track_codec_id(input_context input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2956)

Source: [nestegg.h:300](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L300) · [nestegg.h:310](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_codec_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)


<a id="method-capi_539a23147bacaa97"></a>
## `nestegg_track_content_enc_key_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `content_enc_key_id` | `const_uchar_ptr_ptr` | Storage for queried id. The content encryption key used. Owned by nestegg and will be freed separately. |
| `content_enc_key_id_length` | `@size_t` | Length of the queried ContentEncKeyId in bytes. |

**LMX result type:** `int`.

```c
int nestegg_track_content_enc_key_id ( nestegg * context , unsigned int track , unsigned char const * * content_enc_key_id , size_t * content_enc_key_id_length )
```

Query the ContentEncKeyId for `track.` Will return an error if the track in not encrypted, or is not recognized.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_content_enc_key_id`](../video.lm2#L2799):**

```lm2
video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3347)

Source: [nestegg.h:363](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L363) · [nestegg.h:372](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_content_enc_key_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)


<a id="method-capi_733291c55bf38748"></a>
## `nestegg_track_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `tracks` | `@uint` | Storage for the queried track count. |

**LMX result type:** `int`.

```c
int nestegg_track_count ( nestegg * context , unsigned int * tracks )
```

Query the number of tracks in the media stream.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_count`](../video.lm2#L2690):**

```lm2
video\nestegg\nestegg_track_count(input_context input_tracks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2796)

Source: [nestegg.h:251](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L251) · [nestegg.h:256](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)


<a id="method-capi_7822adac378c2a23"></a>
## `nestegg_track_default_duration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `duration` | `@uint64_t` | Storage for the default duration in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_track_default_duration ( nestegg * context , unsigned int track , uint64_t * duration )
```

Query the default frame duration for `track.` For a video track, this is typically the inverse of the video frame rate.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_default_duration`](../video.lm2#L2903):**

```lm2
video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3419)

Source: [nestegg.h:376](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L376) · [nestegg.h:383](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_default_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)


<a id="method-capi_2841089fd82ca616"></a>
## `nestegg_track_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_encoding ( nestegg * context , unsigned int track )
```

Query the encoding status for `track.` If a track has multiple encodings the first will be returned.

**Result:** #NESTEGG_ENCODING_COMPRESSION The track is compressed, but not encrypted.
#NESTEGG_ENCODING_ENCRYPTION The track is encrypted and compressed.
-1 Error.

**Call shape [`nestegg_track_encoding`](../video.lm2#L2756):**

```lm2
video\nestegg\nestegg_track_encoding(input_context input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3317)

Source: [nestegg.h:354](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L354) · [nestegg.h:361](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_encoding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)


<a id="method-capi_3e7869317e00aff3"></a>
## `nestegg_track_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `tstamp` | `uint64_t` | Absolute timestamp in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_track_seek ( nestegg * context , unsigned int track , uint64_t tstamp )
```

Seek `track` to `tstamp.` Stream seek will terminate at the earliest key point in the stream at or before `tstamp.` Other tracks in the stream will output packets with unspecified but nearby timestamps.

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_seek`](../video.lm2#L2920):**

```lm2
video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2888)

Source: [nestegg.h:281](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L281) · [nestegg.h:289](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)


<a id="method-capi_8c60cd4a03dcbfe9"></a>
## `nestegg_track_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_type ( nestegg * context , unsigned int track )
```

Query the type specified by `track.`

**Result:** #NESTEGG_TRACK_VIDEO   Track type is video.
#NESTEGG_TRACK_AUDIO   Track type is audio.
#NESTEGG_TRACK_UNKNOWN Track type is unknown.
-1 Error.

**Call shape [`nestegg_track_type`](../video.lm2#L2765):**

```lm2
video\nestegg\nestegg_track_type(input_context input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2934)

Source: [nestegg.h:291](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L291) · [nestegg.h:298](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_type](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)


<a id="method-capi_086d87a73a2b1579"></a>
## `nestegg_track_video_params`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `params` | `@nestegg_video_params` | Storage for the queried video parameters. |

**LMX result type:** `int`.

```c
int nestegg_track_video_params ( nestegg * context , unsigned int track , nestegg_video_params * params )
```

Query the video parameters specified by `track.`

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_video_params`](../video.lm2#L2853):**

```lm2
video\nestegg\nestegg_track_video_params(input_context input_track input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3146)

Source: [nestegg.h:336](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L336) · [nestegg.h:342](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_track_video_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)


<a id="method-capi_e8192bcbe59db5ff"></a>
## `nestegg_tstamp_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `scale` | `@uint64_t` | Storage for the queried scale factor. |

**LMX result type:** `int`.

```c
int nestegg_tstamp_scale ( nestegg * context , uint64_t * scale )
```

Query the tstamp scale of the media stream in nanoseconds.

**Result:** 0 Success.
-1 Error.

note: Timestamps presented by nestegg have been scaled by this value
before presentation to the caller.

**Call shape [`nestegg_tstamp_scale`](../video.lm2#L2731):**

```lm2
video\nestegg\nestegg_tstamp_scale(input_context input_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nestegg.c:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2787)

Source: [nestegg.h:242](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L242) · [nestegg.h:249](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [Repository: nestegg: nestegg_tstamp_scale](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)
