# media:nestegg — method reference

Pinned source version: `767aab25013acefbdcc6d68a2a7a2c9081303e3f`. License: ISC.

<a id="example"></a>
## LMX example · `nestegg_sniff_webm`

Test whether four zero bytes can begin a WebM stream.

```lm2
DetectWebm:
    const: @uchar: header
    return: int
    run:
        size_t: length := 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

The result is 0 because the required EBML header at the start of a WebM file is missing.

[`nestegg_sniff_webm`](#method-capi_10edd758cdb5fa82)

## Practical examples

- [Identify WebM from its EBML header](#scenario-more_systems_webm_signature)

## Function examples

[`nestegg_read_reset`](#worked-capi_e6da36f56a9a2c5a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_bf627c39be5dfc64"></a>
## `nestegg_destroy`

Destroy a nestegg context and free associated memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | #nestegg context to be freed.  @see nestegg_init |

```c
void nestegg_destroy ( nestegg * context )
```

**Native result:** `void`.

**Call shape [`nestegg_destroy`](../video.lm2#L3028):**

```lm2
video\nestegg\nestegg_destroy(input_context)
```

**C implementation:** [nestegg.c:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2755)

Source: [nestegg.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-231) · [LMX adapter: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023) · [nestegg.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-233) · [LMX adapter: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:233 (nestegg: nestegg_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-233) · [LMX adapter: video.lm2:3023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3023)


<a id="method-capi_bf4e76c6c116bd73"></a>
## `nestegg_duration`

Query the duration of the media stream in nanoseconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `duration` | `@uint64_t` | Storage for the queried duration. |

**LMX result type:** `int`.

```c
int nestegg_duration ( nestegg * context , uint64_t * duration )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_duration`](../video.lm2#L2685):**

```lm2
video\nestegg\nestegg_duration(input_context input_duration)
```

**C implementation:** [nestegg.c:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2765)

Source: [nestegg.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-235) · [LMX adapter: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676) · [nestegg.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-240) · [LMX adapter: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:240 (nestegg: nestegg_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-240) · [LMX adapter: video.lm2:2676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2676)


<a id="method-capi_143237ad0fb250a4"></a>
## `nestegg_free_packet`

Destroy a nestegg_packet and free associated memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | #nestegg_packet to be freed. @see nestegg_read_packet |

```c
void nestegg_free_packet ( nestegg_packet * packet )
```

**Native result:** `void`.

**Call shape [`nestegg_free_packet`](../video.lm2#L3061):**

```lm2
video\nestegg\nestegg_free_packet(input_packet)
```

**C implementation:** [nestegg.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3761)

Source: [nestegg.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-421) · [LMX adapter: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056) · [nestegg.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-423) · [LMX adapter: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:423 (nestegg: nestegg_free_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-423) · [LMX adapter: video.lm2:3056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3056)


<a id="method-capi_9d7e3bfa6b458193"></a>
## `nestegg_get_cue_point`

Query the start and end offset for a particular cluster.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_get_cue_point`](../video.lm2#L2802):**

```lm2
video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
```

**C implementation:** [nestegg.c:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2803)

Source: [nestegg.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-258) · [LMX adapter: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785) · [nestegg.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-268) · [LMX adapter: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:268 (nestegg: nestegg_get_cue_point)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-268) · [LMX adapter: video.lm2:2785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2785)


<a id="method-capi_17acc50677033048"></a>
## `nestegg_has_cues`

Query the presence of cues.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |

**LMX result type:** `int`.

```c
int nestegg_has_cues ( nestegg * context )
```

**Result:** 0 The media has no cues.
1 The media has cues.

**Call shape [`nestegg_has_cues`](../video.lm2#L3012):**

```lm2
video\nestegg\nestegg_has_cues(input_context)
```

**C implementation:** [nestegg.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3953)

Source: [nestegg.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-548) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005) · [nestegg.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-552) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:552 (nestegg: nestegg_has_cues)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-552) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)


<a id="method-capi_e5ab1d9446f52ebb"></a>
## `nestegg_init`

Initialize a nestegg context. During initialization the parser will read forward in the stream processing all elements until the first block of media is reached. All track metadata has been processed at this point.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_init`](../video.lm2#L2940):**

```lm2
video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
```

**C implementation:** [nestegg.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2675)

Source: [nestegg.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-220) · [LMX adapter: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926) · [nestegg.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-229) · [LMX adapter: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:229 (nestegg: nestegg_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-229) · [LMX adapter: video.lm2:2926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2926)


<a id="method-capi_b8c46b23489e6e1d"></a>
## `nestegg_offset_seek`

Seek to `offset.` Stream will seek directly to offset. Must be used to seek to the start of a cluster; the parser will not be able to understand other offsets.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `offset` | `uint64_t` | Absolute offset in bytes. |

**LMX result type:** `int`.

```c
int nestegg_offset_seek ( nestegg * context , uint64_t offset )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_offset_seek`](../video.lm2#L2761):**

```lm2
video\nestegg\nestegg_offset_seek(input_context input_offset)
```

**C implementation:** [nestegg.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2869)

Source: [nestegg.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-272) · [LMX adapter: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751) · [nestegg.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-279) · [LMX adapter: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:279 (nestegg: nestegg_offset_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-279) · [LMX adapter: video.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2751)


<a id="method-capi_9def6d9d2205e8dc"></a>
## `nestegg_packet_additional_data`

Get a pointer to additional data with identifier `id` of additional packet data. If `id` isn't present in the packet, returns -1.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_additional_data`](../video.lm2#L2623):**

```lm2
video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
```

**C implementation:** [nestegg.c:3854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3854)

Source: [nestegg.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-472) · [LMX adapter: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607) · [nestegg.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-482) · [LMX adapter: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:482 (nestegg: nestegg_packet_additional_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-482) · [LMX adapter: video.lm2:2607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2607)


<a id="method-capi_4c74fcf8cb812ce7"></a>
## `nestegg_packet_count`

Query the number of data chunks contained in `packet.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `count` | `@uint` | Storage for the queried chunk count. |

**LMX result type:** `int`.

```c
int nestegg_packet_count ( nestegg_packet * packet , unsigned int * count )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_count`](../video.lm2#L2562):**

```lm2
video\nestegg\nestegg_packet_count(input_packet input_count)
```

**C implementation:** [nestegg.c:3829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3829)

Source: [nestegg.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-454) · [LMX adapter: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553) · [nestegg.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-459) · [LMX adapter: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:459 (nestegg: nestegg_packet_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-459) · [LMX adapter: video.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2553)


<a id="method-capi_737b85f7fb38af76"></a>
## `nestegg_packet_data`

Get a pointer to chunk number `item` of packet data.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_data`](../video.lm2#L2641):**

```lm2
video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
```

**C implementation:** [nestegg.c:3836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3836)

Source: [nestegg.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-461) · [LMX adapter: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627) · [nestegg.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-469) · [LMX adapter: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:469 (nestegg: nestegg_packet_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-469) · [LMX adapter: video.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2627)


<a id="method-capi_d49d119ea0ff5c8e"></a>
## `nestegg_packet_discard_padding`

Returns discard_padding for given packet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `discard_padding` | `@int64_t` | pointer to store discard padding in. |

**LMX result type:** `int`.

```c
int nestegg_packet_discard_padding ( nestegg_packet * packet , int64_t * discard_padding )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_discard_padding`](../video.lm2#L2520):**

```lm2
video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
```

**C implementation:** [nestegg.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3804)

Source: [nestegg.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-485) · [LMX adapter: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511) · [nestegg.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-490) · [LMX adapter: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:490 (nestegg: nestegg_packet_discard_padding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-490) · [LMX adapter: video.lm2:2511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2511)


<a id="method-capi_78230c810cfe533b"></a>
## `nestegg_packet_duration`

Query the duration in nanoseconds of `packet.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `duration` | `@uint64_t` | Storage for the queried duration in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_packet_duration ( nestegg_packet * packet , uint64_t * duration )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_duration`](../video.lm2#L2589):**

```lm2
video\nestegg\nestegg_packet_duration(input_packet input_duration)
```

**C implementation:** [nestegg.c:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3795)

Source: [nestegg.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-447) · [LMX adapter: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580) · [nestegg.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-452) · [LMX adapter: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:452 (nestegg: nestegg_packet_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-452) · [LMX adapter: video.lm2:2580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2580)


<a id="method-capi_fb7e74564808676f"></a>
## `nestegg_packet_encryption`

Query if a packet is encrypted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_encryption ( nestegg_packet * packet )
```

**Result:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE No signal byte, encryption
information not read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED Encrypted bit not
set, encryption information not read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED Encrypted bit set,
encryption infomation read from packet.
#NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Partitioned bit set,
encryption and parition information read from packet.
-1 Error.

**Call shape [`nestegg_packet_encryption`](../video.lm2#L3044):**

```lm2
video\nestegg\nestegg_packet_encryption(input_packet)
```

**C implementation:** [nestegg.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3875)

Source: [nestegg.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-493) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033) · [nestegg.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-504) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:504 (nestegg: nestegg_packet_encryption)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-504) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)


<a id="method-capi_2a6d5f4302b3a832"></a>
## `nestegg_packet_end_offset`

Query the logical stream position after a packet has been fully read. For SimpleBlock packets this is the end of the block; for BlockGroup packets this is the end of the entire group including any BlockDuration, ReferenceBlock, and BlockAdditions elements.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `end_offset` | `@int64_t` | Storage for the queried offset. |

**LMX result type:** `int`.

```c
int nestegg_packet_end_offset ( nestegg_packet * packet , int64_t * end_offset )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_end_offset`](../video.lm2#L2535):**

```lm2
video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
```

**C implementation:** [nestegg.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3822)

Source: [nestegg.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-538) · [LMX adapter: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524) · [nestegg.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-546) · [LMX adapter: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:546 (nestegg: nestegg_packet_end_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-546) · [LMX adapter: video.lm2:2524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2524)


<a id="method-capi_f1fc0486dabc6791"></a>
## `nestegg_packet_has_keyframe`

Query the keyframe status for a given packet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_has_keyframe ( nestegg_packet * packet )
```

**Result:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE   Packet contains no keyframes.
#NESTEGG_PACKET_HAS_KEYFRAME_TRUE    Packet contains keyframes.
#NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Unknown packet keyframe content.
-1 Error.

**Call shape [`nestegg_packet_has_keyframe`](../video.lm2#L3052):**

```lm2
video\nestegg\nestegg_packet_has_keyframe(input_packet)
```

**C implementation:** [nestegg.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3775)

Source: [nestegg.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-425) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033) · [nestegg.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-431) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:431 (nestegg: nestegg_packet_has_keyframe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-431) · [LMX adapter: video.lm2:3033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3033)


<a id="method-capi_c4695af0858ffc8b"></a>
## `nestegg_packet_iv`

Query the IV for an encrypted packet. Expects a packet from an encrypted track, and will return error if given a packet that has no signal btye.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `iv` | `const: @@uchar` | Storage for queried iv. |
| `length` | `@size_t` | Length of returned iv, may be 0. The data is owned by the #nestegg_packet packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_iv ( nestegg_packet * packet , unsigned char const * * iv , size_t * length )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_iv`](../video.lm2#L2489):**

```lm2
video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
```

**C implementation:** [nestegg.c:3900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3900)

Source: [nestegg.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-506) · [LMX adapter: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477) · [nestegg.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-515) · [LMX adapter: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:515 (nestegg: nestegg_packet_iv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-515) · [LMX adapter: video.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2477)


<a id="method-capi_8d69ba33acb9ce16"></a>
## `nestegg_packet_offsets`

Query the packet for offsets.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `partition_offsets` | `const: @@uint32_t` | Storage for queried offsets. |
| `num_offsets` | `@uint8_t` | Length of returned offsets, may be 0. The data is owned by the #nestegg_packet packet. |

**LMX result type:** `int`.

```c
int nestegg_packet_offsets ( nestegg_packet * packet , uint32_t const * * partition_offsets , uint8_t * num_offsets )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_offsets`](../video.lm2#L2506):**

```lm2
video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
```

**C implementation:** [nestegg.c:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3924)

Source: [nestegg.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-518) · [LMX adapter: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494) · [nestegg.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-526) · [LMX adapter: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:526 (nestegg: nestegg_packet_offsets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-526) · [LMX adapter: video.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2494)


<a id="method-capi_423ff4390deb92b0"></a>
## `nestegg_packet_reference_block`

Returns reference_block given packet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `reference_block` | `@int64_t` | pointer to store reference block in. |

**LMX result type:** `int`.

```c
int nestegg_packet_reference_block ( nestegg_packet * packet , int64_t * reference_block )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_reference_block`](../video.lm2#L2548):**

```lm2
video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
```

**C implementation:** [nestegg.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3813)

Source: [nestegg.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-530) · [LMX adapter: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539) · [nestegg.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-535) · [LMX adapter: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:535 (nestegg: nestegg_packet_reference_block)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-535) · [LMX adapter: video.lm2:2539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2539)


<a id="method-capi_e53b4d7e411647eb"></a>
## `nestegg_packet_track`

Query the track number of `packet.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `track` | `@uint` | Storage for the queried zero based track index. |

**LMX result type:** `int`.

```c
int nestegg_packet_track ( nestegg_packet * packet , unsigned int * track )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_track`](../video.lm2#L2575):**

```lm2
video\nestegg\nestegg_packet_track(input_packet input_track)
```

**C implementation:** [nestegg.c:3781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3781)

Source: [nestegg.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-433) · [LMX adapter: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566) · [nestegg.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-438) · [LMX adapter: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:438 (nestegg: nestegg_packet_track)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-438) · [LMX adapter: video.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2566)


<a id="method-capi_7340c45ae49c9152"></a>
## `nestegg_packet_tstamp`

Query the timestamp in nanoseconds of `packet.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `packet` | `@nestegg_packet` | Packet initialized by #nestegg_read_packet. |
| `tstamp` | `@uint64_t` | Storage for the queried timestamp in nanoseconds. |

**LMX result type:** `int`.

```c
int nestegg_packet_tstamp ( nestegg_packet * packet , uint64_t * tstamp )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_packet_tstamp`](../video.lm2#L2602):**

```lm2
video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
```

**C implementation:** [nestegg.c:3788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3788)

Source: [nestegg.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-440) · [LMX adapter: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593) · [nestegg.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-445) · [LMX adapter: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:445 (nestegg: nestegg_packet_tstamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-445) · [LMX adapter: video.lm2:2593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2593)


<a id="method-capi_84009f994768b882"></a>
## `nestegg_read_last_packet`

Read the last packet for a track without affecting current parser state.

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

**Result:** 0       Success.
-1      Error.

**Call shape [`nestegg_read_last_packet`](../video.lm2#L2850):**

```lm2
video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
```

**C implementation:** [nestegg.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3684)

Source: [nestegg.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-403) · [LMX adapter: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839) · [nestegg.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-409) · [LMX adapter: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:409 (nestegg: nestegg_read_last_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-409) · [LMX adapter: video.lm2:2839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2839)


<a id="method-capi_18b563ab2e1eae7f"></a>
## `nestegg_read_packet`

Read a packet of media data. A packet consists of one or more chunks of data associated with a single track. nestegg_read_packet should be called in a loop while the return value is 1 to drive the stream parser forward. @see nestegg_free_packet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Context returned by #nestegg_init. |
| `packet` | `@@nestegg_packet` | Storage for the returned nestegg_packet. |

**LMX result type:** `int`.

```c
int nestegg_read_packet ( nestegg * context , nestegg_packet * * packet )
```

**Result:** 1 Additional packets may be read in subsequent calls.
0 End of stream.
-1 Error.

**Call shape [`nestegg_read_packet`](../video.lm2#L2657):**

```lm2
video\nestegg\nestegg_read_packet(input_context input_packet)
```

**C implementation:** [nestegg.c:3444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3444)

Source: [nestegg.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-392) · [LMX adapter: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646) · [nestegg.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-401) · [LMX adapter: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:401 (nestegg: nestegg_read_packet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-401) · [LMX adapter: video.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2646)


<a id="method-capi_e6da36f56a9a2c5a"></a>
## `nestegg_read_reset`

Reset parser state to the last valid state before nestegg_read_packet failed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |

**LMX result type:** `int`.

```c
int nestegg_read_reset ( nestegg * context )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_read_reset`](../video.lm2#L3019):**

```lm2
video\nestegg\nestegg_read_reset(input_context)
```

<a id="worked-capi_e6da36f56a9a2c5a"></a>
**LMX example · `nestegg_read_reset`**

Compare the result of `nestegg_read_reset` with a reference value `expected` of the same type.

```lm2
int: observed := video\nestegg\nestegg_read_reset(context)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [nestegg.c:3437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3437)

Source: [nestegg.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-386) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005) · [nestegg.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-390) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:390 (nestegg: nestegg_read_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-390) · [LMX adapter: video.lm2:3005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3005)


<a id="method-capi_2aefd2c70e0dc63b"></a>
## `nestegg_read_total_frames_count`

Read total frame count for a track without affecting current parser state.\ This MUST be called before any call to nestegg_read_packet!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `frames_out` | `@uint64_t` | Storage for the returned total frames count. |

**LMX result type:** `int`.

```c
int nestegg_read_total_frames_count ( nestegg * context , uint64_t * frames_out )
```

**Result:** 0         Success.
-1        Error.

**Call shape [`nestegg_read_total_frames_count`](../video.lm2#L2699):**

```lm2
video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
```

**C implementation:** [nestegg.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-4235)

Source: [nestegg.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-413) · [LMX adapter: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689) · [nestegg.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-419) · [LMX adapter: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:419 (nestegg: nestegg_read_total_frames_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-419) · [LMX adapter: video.lm2:2689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2689)


<a id="method-capi_66f52b7e9b1664f1"></a>
## `nestegg_sniff_mkv`

Try to determine if the buffer looks like the beginning of a Mkv file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @uchar` | A buffer containing the beginning of a media file. |
| `length` | `size_t` | The size of the buffer. |

**LMX result type:** `int`.

```c
int nestegg_sniff_mkv ( unsigned char const * buffer , size_t length )
```

**Result:** 0 The file is not a Mkv file.
1 The file is a Mkv Mkv.

**Call shape [`nestegg_sniff_mkv`](../video.lm2#L2464):**

```lm2
video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
```

**C implementation:** [nestegg.c:3981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3981)

Source: [nestegg.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-561) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455) · [nestegg.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-566) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:566 (nestegg: nestegg_sniff_mkv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-566) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)


<a id="method-capi_10edd758cdb5fa82"></a>
## `nestegg_sniff_webm`

Try to determine if the buffer looks like the beginning of a WebM file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @uchar` | A buffer containing the beginning of a media file. |
| `length` | `size_t` | The size of the buffer. |

**LMX result type:** `int`.

```c
int nestegg_sniff_webm ( unsigned char const * buffer , size_t length )
```

**Result:** 0 The file is not a WebM file.
1 The file is a WebM file.

**Call shape [`nestegg_sniff_webm`](../video.lm2#L2472):**

```lm2
video\nestegg\nestegg_sniff_webm(input_buffer input_length)
```

**C implementation:** [nestegg.c:3976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3976)

Source: [nestegg.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-554) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455) · [nestegg.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-559) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:559 (nestegg: nestegg_sniff_webm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-559) · [LMX adapter: video.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2455)

<a id="scenario-more_systems_webm_signature"></a>
**Identify WebM from its EBML header**

EBML stores fields with identifiers and lengths; its DocType field names the container format. Supply a minimal header with DocType=webm.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsWebmSignature:
    return: int
    run:
        []uchar: header := [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
        Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
        Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
        Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
        Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
        return: 0
```

The WebM probe accepts it and the Matroska probe does not. A four-byte truncated input is not identified as WebM either.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0d9c77ab854a72e4"></a>
## `nestegg_track_audio_params`

Query the audio parameters specified by `track.`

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_audio_params`](../video.lm2#L2818):**

```lm2
video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
```

**C implementation:** [nestegg.c:3280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3280)

Source: [nestegg.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-345) · [LMX adapter: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807) · [nestegg.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-351) · [LMX adapter: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:351 (nestegg: nestegg_track_audio_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-351) · [LMX adapter: video.lm2:2807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2807)


<a id="method-capi_0026c79e2638eb9e"></a>
## `nestegg_track_codec_data`

Get a pointer to chunk number `item` of codec initialization data for track.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_codec_data`](../video.lm2#L2921):**

```lm2
video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
```

**C implementation:** [nestegg.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3065)

Source: [nestegg.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-323) · [LMX adapter: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906) · [nestegg.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-333) · [LMX adapter: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:333 (nestegg: nestegg_track_codec_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-333) · [LMX adapter: video.lm2:2906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2906)


<a id="method-capi_671b2b4e6b37e393"></a>
## `nestegg_track_codec_data_count`

Query the number of codec initialization chunks for `track.` Each chunk of data should be passed to the codec initialization functions in the order returned.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_codec_data_count`](../video.lm2#L2867):**

```lm2
video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
```

**C implementation:** [nestegg.c:3013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3013)

Source: [nestegg.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-312) · [LMX adapter: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855) · [nestegg.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-320) · [LMX adapter: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:320 (nestegg: nestegg_track_codec_data_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-320) · [LMX adapter: video.lm2:2855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2855)


<a id="method-capi_78dc994acee1cd41"></a>
## `nestegg_track_codec_id`

Query the codec ID specified by `track.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_codec_id ( nestegg * context , unsigned int track )
```

**Result:** #NESTEGG_CODEC_VP8     Track codec is VP8.
#NESTEGG_CODEC_VP9     Track codec is VP9.
#NESTEGG_CODEC_AV1     Track codec is AV1.
#NESTEGG_CODEC_VORBIS  Track codec is Vorbis.
#NESTEGG_CODEC_OPUS    Track codec is Opus.
#NESTEGG_CODEC_UNKNOWN Track codec is unknown.
-1 Error.

**Call shape [`nestegg_track_codec_id`](../video.lm2#L2728):**

```lm2
video\nestegg\nestegg_track_codec_id(input_context input_track)
```

**C implementation:** [nestegg.c:2956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2956)

Source: [nestegg.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-300) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-310) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:310 (nestegg: nestegg_track_codec_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-310) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)


<a id="method-capi_539a23147bacaa97"></a>
## `nestegg_track_content_enc_key_id`

Query the ContentEncKeyId for `track.` Will return an error if the track in not encrypted, or is not recognized.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |
| `content_enc_key_id` | `const: @@uchar` | Storage for queried id. The content encryption key used. Owned by nestegg and will be freed separately. |
| `content_enc_key_id_length` | `@size_t` | Length of the queried ContentEncKeyId in bytes. |

**LMX result type:** `int`.

```c
int nestegg_track_content_enc_key_id ( nestegg * context , unsigned int track , unsigned char const * * content_enc_key_id , size_t * content_enc_key_id_length )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_content_enc_key_id`](../video.lm2#L2780):**

```lm2
video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
```

**C implementation:** [nestegg.c:3347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3347)

Source: [nestegg.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-363) · [LMX adapter: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766) · [nestegg.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-372) · [LMX adapter: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:372 (nestegg: nestegg_track_content_enc_key_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-372) · [LMX adapter: video.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2766)


<a id="method-capi_733291c55bf38748"></a>
## `nestegg_track_count`

Query the number of tracks in the media stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `tracks` | `@uint` | Storage for the queried track count. |

**LMX result type:** `int`.

```c
int nestegg_track_count ( nestegg * context , unsigned int * tracks )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_count`](../video.lm2#L2671):**

```lm2
video\nestegg\nestegg_track_count(input_context input_tracks)
```

**C implementation:** [nestegg.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2796)

Source: [nestegg.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-251) · [LMX adapter: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662) · [nestegg.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-256) · [LMX adapter: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:256 (nestegg: nestegg_track_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-256) · [LMX adapter: video.lm2:2662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2662)


<a id="method-capi_7822adac378c2a23"></a>
## `nestegg_track_default_duration`

Query the default frame duration for `track.` For a video track, this is typically the inverse of the video frame rate.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_default_duration`](../video.lm2#L2884):**

```lm2
video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
```

**C implementation:** [nestegg.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3419)

Source: [nestegg.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-376) · [LMX adapter: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872) · [nestegg.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-383) · [LMX adapter: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:383 (nestegg: nestegg_track_default_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-383) · [LMX adapter: video.lm2:2872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2872)


<a id="method-capi_2841089fd82ca616"></a>
## `nestegg_track_encoding`

Query the encoding status for `track.` If a track has multiple encodings the first will be returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_encoding ( nestegg * context , unsigned int track )
```

**Result:** #NESTEGG_ENCODING_COMPRESSION The track is compressed, but not encrypted.
#NESTEGG_ENCODING_ENCRYPTION The track is encrypted and compressed.
-1 Error.

**Call shape [`nestegg_track_encoding`](../video.lm2#L2737):**

```lm2
video\nestegg\nestegg_track_encoding(input_context input_track)
```

**C implementation:** [nestegg.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3317)

Source: [nestegg.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-354) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-361) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:361 (nestegg: nestegg_track_encoding)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-361) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)


<a id="method-capi_3e7869317e00aff3"></a>
## `nestegg_track_seek`

Seek `track` to `tstamp.` Stream seek will terminate at the earliest key point in the stream at or before `tstamp.` Other tracks in the stream will output packets with unspecified but nearby timestamps.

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_seek`](../video.lm2#L2901):**

```lm2
video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
```

**C implementation:** [nestegg.c:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2888)

Source: [nestegg.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-281) · [LMX adapter: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889) · [nestegg.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-289) · [LMX adapter: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:289 (nestegg: nestegg_track_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-289) · [LMX adapter: video.lm2:2889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2889)


<a id="method-capi_8c60cd4a03dcbfe9"></a>
## `nestegg_track_type`

Query the type specified by `track.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `track` | `uint` | Zero based track number. |

**LMX result type:** `int`.

```c
int nestegg_track_type ( nestegg * context , unsigned int track )
```

**Result:** #NESTEGG_TRACK_VIDEO   Track type is video.
#NESTEGG_TRACK_AUDIO   Track type is audio.
#NESTEGG_TRACK_UNKNOWN Track type is unknown.
-1 Error.

**Call shape [`nestegg_track_type`](../video.lm2#L2746):**

```lm2
video\nestegg\nestegg_track_type(input_context input_track)
```

**C implementation:** [nestegg.c:2934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2934)

Source: [nestegg.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-291) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717) · [nestegg.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-298) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:298 (nestegg: nestegg_track_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-298) · [LMX adapter: video.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2717)


<a id="method-capi_086d87a73a2b1579"></a>
## `nestegg_track_video_params`

Query the video parameters specified by `track.`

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

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_track_video_params`](../video.lm2#L2834):**

```lm2
video\nestegg\nestegg_track_video_params(input_context input_track input_params)
```

**C implementation:** [nestegg.c:3146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-3146)

Source: [nestegg.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-336) · [LMX adapter: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823) · [nestegg.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-342) · [LMX adapter: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:342 (nestegg: nestegg_track_video_params)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-342) · [LMX adapter: video.lm2:2823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2823)


<a id="method-capi_e8192bcbe59db5ff"></a>
## `nestegg_tstamp_scale`

Query the tstamp scale of the media stream in nanoseconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@nestegg` | Stream context initialized by #nestegg_init. |
| `scale` | `@uint64_t` | Storage for the queried scale factor. |

**LMX result type:** `int`.

```c
int nestegg_tstamp_scale ( nestegg * context , uint64_t * scale )
```

**Result:** 0 Success.
-1 Error.

**Call shape [`nestegg_tstamp_scale`](../video.lm2#L2712):**

```lm2
video\nestegg\nestegg_tstamp_scale(input_context input_scale)
```

<details>
<summary>Details from the library documentation</summary>

note: Timestamps presented by nestegg have been scaled by this value
before presentation to the caller.

</details>

**C implementation:** [nestegg.c:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=en#line-2787)

Source: [nestegg.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-242) · [LMX adapter: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703) · [nestegg.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-249) · [LMX adapter: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebM](https://en.wikipedia.org/wiki/WebM) · [C source: nestegg.h:249 (nestegg: nestegg_tstamp_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=en#line-249) · [LMX adapter: video.lm2:2703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2703)
