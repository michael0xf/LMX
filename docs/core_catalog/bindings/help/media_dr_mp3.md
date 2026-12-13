# media:dr_mp3 — method reference

Pinned source version: `0.7.5`. License: Unlicense OR MIT-0.

<a id="example"></a>
## LMX example · `drmp3dec_decode_frame`

After `drmp3dec_init`, supply 16 zero bytes. Reserve frame information and space for `DRMP3_MAX_SAMPLES_PER_FRAME` samples.

```lm2
ReadMp3Frame:
    @audio\dr_mp3\drmp3dec: decoder
    const: @audio\dr_mp3\drmp3_uint8: data
    @: samples
    @audio\dr_mp3\drmp3dec_frame_info: information
    return: int
    run:
        int: size := 16
        return: audio\dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

The input contains no audio frame. The result is 0, so there are no samples to read from the output.

[`drmp3dec_decode_frame`](#method-capi_decf731eafcbadf0)

## Practical examples

- [Convert audio samples to 16-bit PCM](#scenario-more_systems_mp3_pcm_quantize)

## Function examples

[`drmp3_get_mp3_frame_count`](#worked-capi_3af2fcdadc405762)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_ffb82c47e638cc0a"></a>
## `drmp3_bind_seek_table`

Binds a seek table to the decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `seekPointCount` | `drmp3_uint32` | Number of entries in the seek-point table bound to the decoder. † |
| `pSeekPoints` | `@drmp3_seek_point` | Seek-point entries mapping stream byte offsets to PCM positions; the decoder references this array while it is bound. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_bind_seek_table ( drmp3 * pMP3 , drmp3_uint32 seekPointCount , drmp3_seek_point * pSeekPoints )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_bind_seek_table`](../audio.lm2#L2783):**

```lm2
audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
```

<details>
<summary>Details from the library documentation</summary>

This does _not_ make a copy of pSeekPoints - it only references it. It is up to the application to ensure this
remains valid while it is bound to the decoder.

Use drmp3_calculate_seek_points() to calculate the seek points.

</details>

**Implementation in header:** [dr_mp3.h:4927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4927) · [LMX adapter: audio.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)

Source: [dr_mp3.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-544) · [LMX adapter: audio.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772) · [dr_mp3.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-552) · [LMX adapter: audio.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:552 (dr_mp3: drmp3_bind_seek_table)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-552) · [LMX adapter: audio.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2772)


<a id="method-capi_02b6cd57bf5d28c2"></a>
## `drmp3_calculate_seek_points`

Calculates the seekpoints based on PCM frames. This is slow.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pSeekPointCount` | `@drmp3_uint32` | On input, requested number of seek points; on output, actual number generated, which may be smaller. † |
| `pSeekPoints` | `@drmp3_seek_point` | Destination array for calculated seek points; its capacity covers the requested input count. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_calculate_seek_points ( drmp3 * pMP3 , drmp3_uint32 * pSeekPointCount , drmp3_seek_point * pSeekPoints )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_calculate_seek_points`](../audio.lm2#L2846):**

```lm2
audio\dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
```

<details>
<summary>Details from the library documentation</summary>

pSeekpoint count is a pointer to a uint32 containing the seekpoint count. On input it contains the desired count.
On output it contains the actual count. The reason for this design is that the client may request too many
seekpoints, in which case dr_mp3 will return a corrected count.

Note that seektable seeking is not quite sample exact when the MP3 stream contains inconsistent sample rates.

</details>

**Implementation in header:** [dr_mp3.h:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4817) · [LMX adapter: audio.lm2:2834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)

Source: [dr_mp3.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-533) · [LMX adapter: audio.lm2:2834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834) · [dr_mp3.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-542) · [LMX adapter: audio.lm2:2834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:542 (dr_mp3: drmp3_calculate_seek_points)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-542) · [LMX adapter: audio.lm2:2834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2834)


<a id="method-capi_dca02f86a9ac18f9"></a>
## `drmp3_free`

Frees any memory that was allocated by a public drmp3 API.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory allocated by this decoder library to release. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

```c
DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `void`.

**Call shape [`drmp3_free`](../audio.lm2#L2635):**

```lm2
audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5159) · [LMX adapter: audio.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)

Source: [dr_mp3.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-578) · [LMX adapter: audio.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627) · [dr_mp3.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-581) · [LMX adapter: audio.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:581 (dr_mp3: drmp3_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-581) · [LMX adapter: audio.lm2:2627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2627)


<a id="method-capi_5b23779478a1ccfb"></a>
## `drmp3_get_mp3_and_pcm_frame_count`

Calculates the total number of MP3 and PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pMP3FrameCount` | `@drmp3_uint64` | Receives the count of compressed MP3 frames in the stream. † |
| `pPCMFrameCount` | `@drmp3_uint64` | Receives the count of decoded multichannel PCM frames in the stream. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_get_mp3_and_pcm_frame_count ( drmp3 * pMP3 , drmp3_uint64 * pMP3FrameCount , drmp3_uint64 * pPCMFrameCount )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_get_mp3_and_pcm_frame_count`](../audio.lm2#L2861):**

```lm2
audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
```

<details>
<summary>Details from the library documentation</summary>

This is equivalent to calling drmp3_get_mp3_frame_count() and drmp3_get_pcm_frame_count() except that it's more efficient.

</details>

**Implementation in header:** [dr_mp3.h:4690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4690) · [LMX adapter: audio.lm2:2851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)

Source: [dr_mp3.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-525) · [LMX adapter: audio.lm2:2851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851) · [dr_mp3.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-531) · [LMX adapter: audio.lm2:2851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:531 (dr_mp3: drmp3_get_mp3_and_pcm_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-531) · [LMX adapter: audio.lm2:2851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2851)


<a id="method-capi_3af2fcdadc405762"></a>
## `drmp3_get_mp3_frame_count`

Calculates the total number of MP3 frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |

**LMX result type:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )
```

**Native result:** `drmp3_uint64`.

**Call shape [`drmp3_get_mp3_frame_count`](../audio.lm2#L2916):**

```lm2
audio\dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
```

<a id="worked-capi_3af2fcdadc405762"></a>
**LMX example · `drmp3_get_mp3_frame_count`**

Collect the inputs of `drmp3_get_mp3_frame_count` in one method description.

```lm2
ReadDrmp3GetMp3FrameCount:
    @audio\dr_mp3\drmp3: pMP3
    return: audio\dr_mp3\drmp3_uint64
    run:
        return: audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3)
```

Calling `run` yields a `drmp3_uint64` value that another method of the same input type can receive.

**Implementation in header:** [dr_mp3.h:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4785) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

Source: [dr_mp3.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-519) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909) · [dr_mp3.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-523) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:523 (dr_mp3: drmp3_get_mp3_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-523) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)


<a id="method-capi_d184673810071299"></a>
## `drmp3_get_pcm_frame_count`

Calculates the total number of PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Should be considered a hint. Unreliable for malformed streams. Runs in linear time. Returns 0 on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |

**LMX result type:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )
```

**Native result:** `drmp3_uint64`.

**Call shape [`drmp3_get_pcm_frame_count`](../audio.lm2#L2924):**

```lm2
audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
```

**Implementation in header:** [dr_mp3.h:4751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4751) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

Source: [dr_mp3.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-513) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909) · [dr_mp3.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-517) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:517 (dr_mp3: drmp3_get_pcm_frame_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-517) · [LMX adapter: audio.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2909)


<a id="method-capi_e085bfdfad662f72"></a>
## `drmp3_init`

Initializes an MP3 decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `onRead` | `drmp3_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drmp3_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drmp3_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `onMeta` | `drmp3_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init ( drmp3 * pMP3 , drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , drmp3_meta_proc onMeta , void * pUserData , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init`](../audio.lm2#L2767):**

```lm2
audio\dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

onRead    [in]           The function to call when data needs to be read from the client.
onSeek    [in]           The function to call when the read position of the client data needs to move.
onTell    [in]           The function to call when the read position of the client data needs to be retrieved.
pUserData [in, optional] A pointer to application defined data that will be passed to onRead and onSeek.

Returns true if successful; false otherwise.

Close the loader with drmp3_uninit().

See also: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

</details>

**Implementation in header:** [dr_mp3.h:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3463) · [LMX adapter: audio.lm2:2748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)

Source: [dr_mp3.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-445) · [LMX adapter: audio.lm2:2748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748) · [dr_mp3.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-459) · [LMX adapter: audio.lm2:2748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:459 (dr_mp3: drmp3_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-459) · [LMX adapter: audio.lm2:2748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2748)


<a id="method-capi_4e5b4cd0e49f2b71"></a>
## `drmp3_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pFilePath` | `const: @char` | Filesystem path of the encoded audio file to open. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_file`](../audio.lm2#L2670):**

```lm2
audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:4237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4237) · [LMX adapter: audio.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)

Source: [dr_mp3.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-483) · [LMX adapter: audio.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:483 (dr_mp3: drmp3_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-483) · [LMX adapter: audio.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2660)


<a id="method-capi_e2badf4fd026a58a"></a>
## `drmp3_init_file_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pFilePath` | `const: @wchar_t` | Filesystem path of the encoded audio file as a wide-character string. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_file_w`](../audio.lm2#L2743):**

```lm2
audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4242) · [LMX adapter: audio.lm2:2733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)

Source: [dr_mp3.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-484) · [LMX adapter: audio.lm2:2733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:484 (dr_mp3: drmp3_init_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-484) · [LMX adapter: audio.lm2:2733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2733)


<a id="method-capi_3c59bd94c51fe71e"></a>
## `drmp3_init_file_with_metadata`

Initializes an MP3 decoder from a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pFilePath` | `const: @char` | Filesystem path of the encoded audio file to open. † |
| `onMeta` | `drmp3_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `pUserDataMeta` | `@` | Application context supplied to the metadata callback. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_file_with_metadata`](../audio.lm2#L2655):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

This holds the internal FILE object until drmp3_uninit() is called. Keep this in mind if you're caching drmp3
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

</details>

**Implementation in header:** [dr_mp3.h:4189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4189) · [LMX adapter: audio.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)

Source: [dr_mp3.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-473) · [LMX adapter: audio.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640) · [dr_mp3.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-480) · [LMX adapter: audio.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:480 (dr_mp3: drmp3_init_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-480) · [LMX adapter: audio.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2640)


<a id="method-capi_f2e026c539af0c54"></a>
## `drmp3_init_file_with_metadata_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pFilePath` | `const: @wchar_t` | Filesystem path of the encoded audio file as a wide-character string. † |
| `onMeta` | `drmp3_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `pUserDataMeta` | `@` | Application context supplied to the metadata callback. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_file_with_metadata_w`](../audio.lm2#L2728):**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4213) · [LMX adapter: audio.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)

Source: [dr_mp3.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-481) · [LMX adapter: audio.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:481 (dr_mp3: drmp3_init_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-481) · [LMX adapter: audio.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2714)


<a id="method-capi_71510c3f6821670c"></a>
## `drmp3_init_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pData` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Number of encoded audio bytes available in the input memory buffer. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_memory`](../audio.lm2#L2709):**

```lm2
audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3573) · [LMX adapter: audio.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)

Source: [dr_mp3.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-470) · [LMX adapter: audio.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:470 (dr_mp3: drmp3_init_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-470) · [LMX adapter: audio.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2697)


<a id="method-capi_dbbf5f7627f74072"></a>
## `drmp3_init_memory_with_metadata`

Initializes an MP3 decoder from a block of memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `pData` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Number of encoded audio bytes available in the input memory buffer. † |
| `onMeta` | `drmp3_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `pUserDataMeta` | `@` | Application context supplied to the metadata callback. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_init_memory_with_metadata`](../audio.lm2#L2692):**

```lm2
audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
the lifetime of the drmp3 object.

The buffer should contain the contents of the entire MP3 file.

</details>

**Implementation in header:** [dr_mp3.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-3538) · [LMX adapter: audio.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)

Source: [dr_mp3.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-461) · [LMX adapter: audio.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675) · [dr_mp3.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-469) · [LMX adapter: audio.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:469 (dr_mp3: drmp3_init_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-469) · [LMX adapter: audio.lm2:2675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2675)


<a id="method-capi_72b8288581f542a9"></a>
## `drmp3_malloc`

Allocates a block of memory on the heap.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sz` | `size_t` | Number of heap bytes to allocate. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@`.

```c
DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `void *`.

**Call shape [`drmp3_malloc`](../audio.lm2#L2895):**

```lm2
audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5150) · [LMX adapter: audio.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)

Source: [dr_mp3.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-573) · [LMX adapter: audio.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886) · [dr_mp3.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-576) · [LMX adapter: audio.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:576 (dr_mp3: drmp3_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-576) · [LMX adapter: audio.lm2:2886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2886)


<a id="method-capi_a73287fd983ed9d4"></a>
## `drmp3_open_and_read_pcm_frames_f32`

Opens an decodes an entire MP3 stream as a single operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drmp3_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drmp3_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drmp3_open_and_read_pcm_frames_f32`](../audio.lm2#L2622):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

On output pConfig will receive the channel count and sample rate of the stream.

Free the returned pointer with drmp3_free().

</details>

**Implementation in header:** [dr_mp3.h:5086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5086) · [LMX adapter: audio.lm2:2603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)

Source: [dr_mp3.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-555) · [LMX adapter: audio.lm2:2603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603) · [dr_mp3.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-562) · [LMX adapter: audio.lm2:2603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:562 (dr_mp3: drmp3_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-562) · [LMX adapter: audio.lm2:2603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2603)


<a id="method-capi_467d2b60e547912c"></a>
## `drmp3_open_and_read_pcm_frames_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drmp3_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drmp3_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape [`drmp3_open_and_read_pcm_frames_s16`](../audio.lm2#L2599):**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5096) · [LMX adapter: audio.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)

Source: [dr_mp3.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-563) · [LMX adapter: audio.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:563 (dr_mp3: drmp3_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-563) · [LMX adapter: audio.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2581)


<a id="method-capi_3b890ca4e6169b3e"></a>
## `drmp3_open_file_and_read_pcm_frames_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filePath` | `const: @char` | Filesystem path of the encoded audio file to open. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drmp3_open_file_and_read_pcm_frames_f32`](../audio.lm2#L2525):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5129) · [LMX adapter: audio.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)

Source: [dr_mp3.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-569) · [LMX adapter: audio.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:569 (dr_mp3: drmp3_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-569) · [LMX adapter: audio.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2513)


<a id="method-capi_fb5ea65dcbaa74b6"></a>
## `drmp3_open_file_and_read_pcm_frames_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filePath` | `const: @char` | Filesystem path of the encoded audio file to open. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape [`drmp3_open_file_and_read_pcm_frames_s16`](../audio.lm2#L2509):**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5139) · [LMX adapter: audio.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)

Source: [dr_mp3.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-570) · [LMX adapter: audio.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:570 (dr_mp3: drmp3_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-570) · [LMX adapter: audio.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2497)


<a id="method-capi_96123dd58c6e46f8"></a>
## `drmp3_open_memory_and_read_pcm_frames_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pData` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Number of encoded audio bytes available in the input memory buffer. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drmp3_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L2576):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5107) · [LMX adapter: audio.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)

Source: [dr_mp3.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-565) · [LMX adapter: audio.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:565 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-565) · [LMX adapter: audio.lm2:2562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2562)


<a id="method-capi_6f5de296d84f8864"></a>
## `drmp3_open_memory_and_read_pcm_frames_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pData` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Number of encoded audio bytes available in the input memory buffer. † |
| `pConfig` | `@drmp3_config` | Receives the decoded stream channel count and sample rate. † |
| `pTotalFrameCount` | `@drmp3_uint64` | Receives the number of PCM frames in the returned decoded sample array. † |
| `pAllocationCallbacks` | `const: @drmp3_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drmp3_int16`.

```c
DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape [`drmp3_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L2558):**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_mp3.h:5117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-5117) · [LMX adapter: audio.lm2:2544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)

Source: [dr_mp3.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-566) · [LMX adapter: audio.lm2:2544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:566 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-566) · [LMX adapter: audio.lm2:2544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2544)


<a id="method-capi_fceecda4040169b4"></a>
## `drmp3_read_pcm_frames_f32`

Reads PCM frames as interleaved 32-bit IEEE floating point PCM.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `framesToRead` | `drmp3_uint64` | Maximum number of decoded PCM frames to read; each contains one sample per channel. † |
| `pBufferOut` | `@float` | Destination array of interleaved 32-bit floating-point PCM samples. † |

**LMX result type:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_f32 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drmp3_uint64`.

**Call shape [`drmp3_read_pcm_frames_f32`](../audio.lm2#L2829):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

</details>

**Implementation in header:** [dr_mp3.h:4404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4404) · [LMX adapter: audio.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)

Source: [dr_mp3.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-492) · [LMX adapter: audio.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818) · [dr_mp3.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-497) · [LMX adapter: audio.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:497 (dr_mp3: drmp3_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-497) · [LMX adapter: audio.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2818)


<a id="method-capi_3ebdcf0c906fed1a"></a>
## `drmp3_read_pcm_frames_s16`

Reads PCM frames as interleaved signed 16-bit integer PCM.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `framesToRead` | `drmp3_uint64` | Maximum number of decoded PCM frames to read; each contains one sample per channel. † |
| `pBufferOut` | `@drmp3_int16` | Destination array of interleaved signed 16-bit integer PCM samples. † |

**LMX result type:** `drmp3_uint64`.

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_s16 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , drmp3_int16 * pBufferOut )
```

**Native result:** `drmp3_uint64`.

**Call shape [`drmp3_read_pcm_frames_s16`](../audio.lm2#L2813):**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

</details>

**Implementation in header:** [dr_mp3.h:4441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4441) · [LMX adapter: audio.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)

Source: [dr_mp3.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-499) · [LMX adapter: audio.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802) · [dr_mp3.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-504) · [LMX adapter: audio.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:504 (dr_mp3: drmp3_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-504) · [LMX adapter: audio.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2802)


<a id="method-capi_1b35f3dee35d54f1"></a>
## `drmp3_seek_to_pcm_frame`

Seeks to a specific frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |
| `frameIndex` | `drmp3_uint64` | PCM-frame index to seek to from the start of decoded audio, distinct from an encoded MP3-frame number. † |

**LMX result type:** `drmp3_bool32`.

```c
DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )
```

**Native result:** `drmp3_bool32`.

**Call shape [`drmp3_seek_to_pcm_frame`](../audio.lm2#L2797):**

```lm2
audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
```

<details>
<summary>Details from the library documentation</summary>

Note that this is _not_ an MP3 frame, but rather a PCM frame.

</details>

**Implementation in header:** [dr_mp3.h:4672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4672) · [LMX adapter: audio.lm2:2788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)

Source: [dr_mp3.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-506) · [LMX adapter: audio.lm2:2788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788) · [dr_mp3.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-511) · [LMX adapter: audio.lm2:2788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:511 (dr_mp3: drmp3_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-511) · [LMX adapter: audio.lm2:2788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2788)


<a id="method-capi_a101fa4df106c49e"></a>
## `drmp3_uninit`

Uninitializes an MP3 decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMP3` | `@drmp3` | MP3 audio decoder and its current stream state. † |

```c
DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )
```

**Native result:** `void`.

**Call shape [`drmp3_uninit`](../audio.lm2#L2933):**

```lm2
audio\dr_mp3\drmp3_uninit(input_pMP3)
```

**Implementation in header:** [dr_mp3.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-4248) · [LMX adapter: audio.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)

Source: [dr_mp3.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-487) · [LMX adapter: audio.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928) · [dr_mp3.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-490) · [LMX adapter: audio.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:490 (dr_mp3: drmp3_uninit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-490) · [LMX adapter: audio.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2928)


<a id="method-capi_9d5683221e476793"></a>
## `drmp3_version`

End Inline

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMajor` | `@drmp3_uint32` | Receives the major component of the library version. † |
| `pMinor` | `@drmp3_uint32` | Receives the minor component of the library version. † |
| `pRevision` | `@drmp3_uint32` | Receives the revision component of the library version. † |

```c
DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )
```

**Native result:** `void`.

**Call shape [`drmp3_version`](../audio.lm2#L2945):**

```lm2
audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
```

**Implementation in header:** [dr_mp3.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-604) · [LMX adapter: audio.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)

Source: [dr_mp3.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-238) · [LMX adapter: audio.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938) · [dr_mp3.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-241) · [LMX adapter: audio.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:241 (dr_mp3: drmp3_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-241) · [LMX adapter: audio.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2938)


<a id="method-capi_03e76879a2152b91"></a>
## `drmp3_version_string`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
DRMP3_API const char * drmp3_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`drmp3_version_string`](../audio.lm2#L2904):**

```lm2
audio\dr_mp3\drmp3_version_string()
```

**Implementation in header:** [dr_mp3.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-619) · [LMX adapter: audio.lm2:2899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)

Source: [dr_mp3.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-242) · [LMX adapter: audio.lm2:2899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:242 (dr_mp3: drmp3_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-242) · [LMX adapter: audio.lm2:2899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2899)


<a id="method-capi_decf731eafcbadf0"></a>
## `drmp3dec_decode_frame`

Reads a frame from a low level decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@drmp3dec` | Low-level MP3 decoder state, including synthesis history and the compressed-data reservoir. † |
| `mp3` | `const: @drmp3_uint8` | Input bytes containing the MP3 frame to locate and decode. † |
| `mp3_bytes` | `int` | Number of input MP3 bytes available to the low-level decoder. † |
| `pcm` | `@` | Destination buffer for the frame's decoded interleaved PCM samples. † |
| `info` | `@drmp3dec_frame_info` | Receives frame byte consumption, channel count, sample rate, MPEG layer and bitrate. † |

**LMX result type:** `int`.

```c
DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )
```

**Native result:** `int`.

**Call shape [`drmp3dec_decode_frame`](../audio.lm2#L2881):**

```lm2
audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

**Implementation in header:** [dr_mp3.h:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2342) · [LMX adapter: audio.lm2:2866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)

Source: [dr_mp3.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-308) · [LMX adapter: audio.lm2:2866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866) · [dr_mp3.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-309) · [LMX adapter: audio.lm2:2866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:309 (dr_mp3: drmp3dec_decode_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-309) · [LMX adapter: audio.lm2:2866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2866)


<a id="method-capi_bca8f284b0f812cd"></a>
## `drmp3dec_f32_to_s16`

Helper for converting between f32 and s16.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @float` | Input array of floating-point audio samples. † |
| `out` | `@drmp3_int16` | Destination array for signed 16-bit PCM samples. † |
| `num_samples` | `size_t` | Number of individual samples to convert. † |

```c
DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )
```

**Native result:** `void`.

**Call shape [`drmp3dec_f32_to_s16`](../audio.lm2#L2539):**

```lm2
audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
```

**Implementation in header:** [dr_mp3.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2440) · [LMX adapter: audio.lm2:2530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

Source: [dr_mp3.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-311) · [LMX adapter: audio.lm2:2530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530) · [dr_mp3.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-312) · [LMX adapter: audio.lm2:2530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:312 (dr_mp3: drmp3dec_f32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-312) · [LMX adapter: audio.lm2:2530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2530)

<a id="scenario-more_systems_mp3_pcm_quantize"></a>
**Convert audio samples to 16-bit PCM**

Convert floating samples from −1 to 1 into integer PCM samples. PCM stores each sample’s amplitude without compression.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp3PcmQuantize:
    return: int
    run:
        []float: samples := [-1.0, -0.5, 0.0, 0.5, 1.0]
        [5]short: pcm
        audio\dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
        Standard\assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
        Standard\assert(pcm[3] = 16384 && pcm[4] = 32767)
        Standard\puts("PCM16 = -32768, -16384, 0, 16384, 32767")
        return: 0
```

Zero stays zero, the endpoints become −32768 and 32767, and half-amplitude samples become −16384 and 16384.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bd4b77ae672c761d"></a>
## `drmp3dec_init`

Initializes a low level decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@drmp3dec` | Low-level MP3 decoder state, including synthesis history and the compressed-data reservoir. † |

```c
DRMP3_API void drmp3dec_init ( drmp3dec * dec )
```

**Native result:** `void`.

**Call shape [`drmp3dec_init`](../audio.lm2#L2955):**

```lm2
audio\dr_mp3\drmp3dec_init(input_dec)
```

**Implementation in header:** [dr_mp3.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-2337) · [LMX adapter: audio.lm2:2950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)

Source: [dr_mp3.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-305) · [LMX adapter: audio.lm2:2950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950) · [dr_mp3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-306) · [LMX adapter: audio.lm2:2950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: dr_mp3.h:306 (dr_mp3: drmp3dec_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=en#line-306) · [LMX adapter: audio.lm2:2950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2950)
