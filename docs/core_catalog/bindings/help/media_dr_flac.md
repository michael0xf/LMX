# media:dr_flac — method reference

Pinned source version: `0.13.5`. License: Unlicense OR MIT-0.

<a id="example"></a>
## LMX example · `drflac_seek_to_pcm_frame`

Open a seekable FLAC buffer and read one audio frame. Seek back to the start.

```lm2
RestartFlac:
    @audio\dr_flac\drflac: decoder
    return: audio\dr_flac\drflac_bool32
    run:
        audio\dr_flac\drflac_uint64: firstFrame := 0
        return: audio\dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

A successful seek gives 1. The next read starts at frame 0. Keep the input buffer alive until the decoder closes.

[`drflac_seek_to_pcm_frame`](#method-capi_f08afdc52770e901)

## Practical examples

- [Restore four FLAC samples](#scenario-more_systems_flac_samples)

## Function examples

[`drflac_version_string`](#worked-capi_c0e6c38a3e9ff2aa)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fd74c21c47a41fe2"></a>
## `drflac_close`

Closes the given FLAC decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFlac` | `@drflac` | [in] The decoder to close. |

```c
DRFLAC_API void drflac_close ( drflac * pFlac )
```

**Native result:** `void`.

**Call shape [`drflac_close`](../audio.lm2#L2238):**

```lm2
audio\dr_flac\drflac_close(input_pFlac)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFlac (in)
The decoder to close.

Remarks
-------
This will destroy the decoder object.

See Also
--------
drflac_open()
drflac_open_with_metadata()
drflac_open_file()
drflac_open_file_w()
drflac_open_file_with_metadata()
drflac_open_file_with_metadata_w()
drflac_open_memory()
drflac_open_memory_with_metadata()

</details>

**Implementation in header:** [dr_flac.h:9587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9587) · [LMX adapter: audio.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)

Source: [dr_flac.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-877) · [LMX adapter: audio.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233) · [dr_flac.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-903) · [LMX adapter: audio.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233) · [dr_flac.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-883) · [LMX adapter: audio.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:903 (dr_flac: drflac_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-903) · [LMX adapter: audio.lm2:2233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2233)


<a id="method-capi_b8ac4e94f7c1f22e"></a>
## `drflac_free`

Frees memory that was allocated internally by dr_flac.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory allocated by this decoder library to release. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

```c
DRFLAC_API void drflac_free ( void * p , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `void`.

**Call shape [`drflac_free`](../audio.lm2#L2097):**

```lm2
audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Set pAllocationCallbacks to the same object that was passed to drflac_open_*_and_read_pcm_frames_*(). If you originally passed in NULL, pass in NULL for this.

</details>

**Implementation in header:** [dr_flac.h:12946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12946) · [LMX adapter: audio.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)

Source: [dr_flac.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1201) · [LMX adapter: audio.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089) · [dr_flac.h:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1206) · [LMX adapter: audio.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1206 (dr_flac: drflac_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1206) · [LMX adapter: audio.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2089)


<a id="method-capi_9a30ab5a82f773fb"></a>
## `drflac_init_cuesheet_track_iterator`

Initializes a cuesheet track iterator. This can be used for iterating over the cuesheet tracks in a CUESHEET metadata block.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@drflac_cuesheet_track_iterator` | CUESHEET iterator retaining the current track position and tracks still available. † |
| `trackCount` | `drflac_uint32` | Number of CUESHEET track records available in the metadata block. † |
| `pTrackData` | `const: @` | Encoded CUESHEET track data from the FLAC metadata block. † |

```c
DRFLAC_API void drflac_init_cuesheet_track_iterator ( drflac_cuesheet_track_iterator * pIter , drflac_uint32 trackCount , const void * pTrackData )
```

**Native result:** `void`.

**Call shape [`drflac_init_cuesheet_track_iterator`](../audio.lm2#L2113):**

```lm2
audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
```

**Implementation in header:** [dr_flac.h:12999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12999) · [LMX adapter: audio.lm2:2102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)

Source: [dr_flac.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1255) · [LMX adapter: audio.lm2:2102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102) · [dr_flac.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1259) · [LMX adapter: audio.lm2:2102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1259 (dr_flac: drflac_init_cuesheet_track_iterator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1259) · [LMX adapter: audio.lm2:2102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2102)


<a id="method-capi_af1c823c0d985232"></a>
## `drflac_init_vorbis_comment_iterator`

Initializes a vorbis comment iterator. This can be used for iterating over the vorbis comments in a VORBIS_COMMENT metadata block.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@drflac_vorbis_comment_iterator` | Vorbis-comment iterator retaining the next comment position and remaining comment count. † |
| `commentCount` | `drflac_uint32` | Number of Vorbis-comment records in the supplied metadata. † |
| `pComments` | `const: @` | Encoded length-prefixed Vorbis-comment records from the FLAC metadata block. † |

```c
DRFLAC_API void drflac_init_vorbis_comment_iterator ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 commentCount , const void * pComments )
```

**Native result:** `void`.

**Call shape [`drflac_init_vorbis_comment_iterator`](../audio.lm2#L2203):**

```lm2
audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
```

**Implementation in header:** [dr_flac.h:12958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12958) · [LMX adapter: audio.lm2:2192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)

Source: [dr_flac.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1216) · [LMX adapter: audio.lm2:2192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192) · [dr_flac.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1220) · [LMX adapter: audio.lm2:2192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1220 (dr_flac: drflac_init_vorbis_comment_iterator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1220) · [LMX adapter: audio.lm2:2192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2192)


<a id="method-capi_a992fafae4402adf"></a>
## `drflac_next_cuesheet_track`

Goes to the next cuesheet track in the given iterator. If DRFLAC_FALSE is returned it means there are no more comments.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@drflac_cuesheet_track_iterator` | CUESHEET iterator retaining the current track position and tracks still available. † |
| `pCuesheetTrack` | `@drflac_cuesheet_track` | Receives the next parsed CUESHEET track record, including its offset and index entries. † |

**LMX result type:** `drflac_bool32`.

```c
DRFLAC_API drflac_bool32 drflac_next_cuesheet_track ( drflac_cuesheet_track_iterator * pIter , drflac_cuesheet_track * pCuesheetTrack )
```

**Native result:** `drflac_bool32`.

**Call shape [`drflac_next_cuesheet_track`](../audio.lm2#L2129):**

```lm2
audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
```

**Implementation in header:** [dr_flac.h:13009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-13009) · [LMX adapter: audio.lm2:2118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)

Source: [dr_flac.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1261) · [LMX adapter: audio.lm2:2118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118) · [dr_flac.h:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1262) · [LMX adapter: audio.lm2:2118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1262 (dr_flac: drflac_next_cuesheet_track)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1262) · [LMX adapter: audio.lm2:2118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2118)


<a id="method-capi_f8b08c531ffee621"></a>
## `drflac_next_vorbis_comment`

Goes to the next vorbis comment in the given iterator. If null is returned it means there are no more comments. The returned string is NOT null terminated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@drflac_vorbis_comment_iterator` | Vorbis-comment iterator retaining the next comment position and remaining comment count. † |
| `pCommentLengthOut` | `@drflac_uint32` | Receives the byte length of the returned comment, which has no terminating zero byte. † |

**LMX result type:** `const: @char`.

```c
DRFLAC_API const char * drflac_next_vorbis_comment ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 * pCommentLengthOut )
```

**Native result:** `const char *`.

**Call shape [`drflac_next_vorbis_comment`](../audio.lm2#L2219):**

```lm2
audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
```

**Implementation in header:** [dr_flac.h:12968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12968) · [LMX adapter: audio.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)

Source: [dr_flac.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1222) · [LMX adapter: audio.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208) · [dr_flac.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1226) · [LMX adapter: audio.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1226 (dr_flac: drflac_next_vorbis_comment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1226) · [LMX adapter: audio.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2208)


<a id="method-capi_e55c01161d8af916"></a>
## `drflac_open`

Opens a FLAC decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] The function to call when data needs to be read from the client. |
| `onSeek` | `drflac_seek_proc` | [in] The function to call when the read position of the client data needs to move. |
| `onTell` | `drflac_tell_proc` | [in] The function to call when the read position of the client needs to be queried. |
| `pUserData` | `@` | [in] A pointer to application defined data that will be passed to onRead and onSeek. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open`](../audio.lm2#L2010):**

```lm2
audio\dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead and onSeek.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
Returns a pointer to an object representing the decoder.

Remarks
-------
Close the decoder with `drflac_close()`.

`pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

This function will automatically detect whether or not you are attempting to open a native or Ogg encapsulated FLAC, both of which should work seamlessly
without any manual intervention. Ogg encapsulation also works with multiplexed streams which basically means it can play FLAC encoded audio tracks in videos.

This is the lowest level function for opening a FLAC stream. You can also use `drflac_open_file()` and `drflac_open_memory()` to open the stream from a file or
from a block of memory respectively.

The STREAMINFO block must be present for this to succeed. Use `drflac_open_relaxed()` to open a FLAC stream where the header may not be present.

Use `drflac_open_with_metadata()` if you need access to metadata.

Seek Also
---------
drflac_open_file()
drflac_open_memory()
drflac_open_with_metadata()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9569) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)

Source: [dr_flac.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-710) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-761) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-716) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-719) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-722) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-728) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995) · [dr_flac.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-725) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:761 (dr_flac: drflac_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-761) · [LMX adapter: audio.lm2:1995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1995)


<a id="method-capi_89b4dc8f781f88b4"></a>
## `drflac_open_and_read_pcm_frames_f32`

Same as drflac_open_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drflac_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drflac_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRFLAC_API float * drflac_open_and_read_pcm_frames_f32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drflac_open_and_read_pcm_frames_f32`](../audio.lm2#L2084):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12789) · [LMX adapter: audio.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)

Source: [dr_flac.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1178) · [LMX adapter: audio.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064) · [dr_flac.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1179) · [LMX adapter: audio.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1179 (dr_flac: drflac_open_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1179) · [LMX adapter: audio.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2064)


<a id="method-capi_1100b14cd28755b1"></a>
## `drflac_open_and_read_pcm_frames_s16`

Same as drflac_open_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drflac_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drflac_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_and_read_pcm_frames_s16 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int16 *`.

**Call shape [`drflac_open_and_read_pcm_frames_s16`](../audio.lm2#L2035):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12767) · [LMX adapter: audio.lm2:2015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)

Source: [dr_flac.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1175) · [LMX adapter: audio.lm2:2015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015) · [dr_flac.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1176) · [LMX adapter: audio.lm2:2015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1176 (dr_flac: drflac_open_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1176) · [LMX adapter: audio.lm2:2015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2015)


<a id="method-capi_d0eded0a34f584ee"></a>
## `drflac_open_and_read_pcm_frames_s32`

Opens a FLAC stream from the given callbacks and fully decodes it in a single operation. The return value is a pointer to the sample data as interleaved signed 32-bit PCM. The returned data must be freed with drflac_free().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drflac_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drflac_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_and_read_pcm_frames_s32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int32 *`.

**Call shape [`drflac_open_and_read_pcm_frames_s32`](../audio.lm2#L2060):**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

You can pass in custom memory allocation callbacks via the pAllocationCallbacks parameter. This can be NULL in which
case it will use DRFLAC_MALLOC, DRFLAC_REALLOC and DRFLAC_FREE.

Sometimes a FLAC file won't keep track of the total sample count. In this situation the function will continuously
read samples into a dynamically sized buffer on the heap until no samples are left.

Do not call this function on a broadcast type of stream (like internet radio streams and whatnot).

</details>

**Implementation in header:** [dr_flac.h:12745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12745) · [LMX adapter: audio.lm2:2039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)

Source: [dr_flac.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1161) · [LMX adapter: audio.lm2:2039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039) · [dr_flac.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1173) · [LMX adapter: audio.lm2:2039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1173 (dr_flac: drflac_open_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1173) · [LMX adapter: audio.lm2:2039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2039)


<a id="method-capi_541b7bb70ab5f213"></a>
## `drflac_open_file`

Opens a FLAC decoder from the file at the given path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFileName` | `const: @char` | [in] The path of the file to open, either absolute or relative to the current directory. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file ( const char * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_file`](../audio.lm2#L1735):**

```lm2
audio\dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFileName (in)
The path of the file to open, either absolute or relative to the current directory.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
Close the decoder with drflac_close().

Remarks
-------
This will hold a handle to the file until the decoder is closed with drflac_close(). Some platforms will restrict the number of files a process can have open
at any given time, so keep this mind if you have many decoders open at the same time.

See Also
--------
drflac_open_file_with_metadata()
drflac_open()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9364) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)

Source: [dr_flac.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1014) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725) · [dr_flac.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1049) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725) · [dr_flac.h:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1023) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725) · [dr_flac.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1020) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1049 (dr_flac: drflac_open_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1049) · [LMX adapter: audio.lm2:1725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1725)


<a id="method-capi_7aaf991770aa51a3"></a>
## `drflac_open_file_and_read_pcm_frames_f32`

Same as drflac_open_file_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRFLAC_API float * drflac_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drflac_open_file_and_read_pcm_frames_f32`](../audio.lm2#L1790):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12856) · [LMX adapter: audio.lm2:1776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)

Source: [dr_flac.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1188) · [LMX adapter: audio.lm2:1776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776) · [dr_flac.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1189) · [LMX adapter: audio.lm2:1776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1189 (dr_flac: drflac_open_file_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1189) · [LMX adapter: audio.lm2:1776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1776)


<a id="method-capi_154eaa19d93be1fa"></a>
## `drflac_open_file_and_read_pcm_frames_s16`

Same as drflac_open_file_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int16 *`.

**Call shape [`drflac_open_file_and_read_pcm_frames_s16`](../audio.lm2#L1754):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12834) · [LMX adapter: audio.lm2:1740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)

Source: [dr_flac.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1185) · [LMX adapter: audio.lm2:1740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740) · [dr_flac.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1186) · [LMX adapter: audio.lm2:1740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1186 (dr_flac: drflac_open_file_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1186) · [LMX adapter: audio.lm2:1740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1740)


<a id="method-capi_494f31faa603ddb6"></a>
## `drflac_open_file_and_read_pcm_frames_s32`

Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int32 *`.

**Call shape [`drflac_open_file_and_read_pcm_frames_s32`](../audio.lm2#L1772):**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12812) · [LMX adapter: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)

Source: [dr_flac.h:1182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1182) · [LMX adapter: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758) · [dr_flac.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1183) · [LMX adapter: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1183 (dr_flac: drflac_open_file_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1183) · [LMX adapter: audio.lm2:1758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1758)


<a id="method-capi_346e0280b5c335c6"></a>
## `drflac_open_file_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFileName` | `const: @wchar_t` | Filesystem path of the encoded audio file as a wide-character string. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_w ( const wchar_t * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_file_w`](../audio.lm2#L1918):**

```lm2
audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:9383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9383) · [LMX adapter: audio.lm2:1910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)

Source: [dr_flac.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1050) · [LMX adapter: audio.lm2:1910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1050 (dr_flac: drflac_open_file_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1050) · [LMX adapter: audio.lm2:1910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1910)


<a id="method-capi_c8ef8cb4e9b58217"></a>
## `drflac_open_file_with_metadata`

Opens a FLAC decoder from the file at the given path and notifies the caller of the metadata chunks (album art, etc.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFileName` | `const: @char` | [in] The path of the file to open, either absolute or relative to the current directory. |
| `onMeta` | `drflac_meta_proc` | [in] The callback to fire for each metadata block. |
| `pUserData` | `@` | [in] A pointer to the user data to pass to the metadata callback. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_with_metadata ( const char * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_file_with_metadata`](../audio.lm2#L1720):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFileName (in)
The path of the file to open, either absolute or relative to the current directory.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

onMeta (in)
The callback to fire for each metadata block.

pUserData (in)
A pointer to the user data to pass to the metadata callback.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Remarks
-------
Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

See Also
--------
drflac_open_with_metadata()
drflac_open()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9402) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)

Source: [dr_flac.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1052) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1085) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1064) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1061) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1058) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705) · [dr_flac.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1067) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1085 (dr_flac: drflac_open_file_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1085) · [LMX adapter: audio.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1705)


<a id="method-capi_a1f14027539b1d43"></a>
## `drflac_open_file_with_metadata_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFileName` | `const: @wchar_t` | Filesystem path of the encoded audio file as a wide-character string. † |
| `onMeta` | `drflac_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_file_with_metadata_w ( const wchar_t * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_file_with_metadata_w`](../audio.lm2#L1905):**

```lm2
audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:9421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9421) · [LMX adapter: audio.lm2:1893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)

Source: [dr_flac.h:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1086) · [LMX adapter: audio.lm2:1893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1086 (dr_flac: drflac_open_file_with_metadata_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1086) · [LMX adapter: audio.lm2:1893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1893)


<a id="method-capi_69054cdaa7adc713"></a>
## `drflac_open_memory`

Opens a FLAC decoder from a pre-allocated block of memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pData` | `const: @` | [in] A pointer to the raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] The size in bytes of `data`. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_memory ( const void * pData , size_t dataSize , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_memory`](../audio.lm2#L1827):**

```lm2
audio\dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pData (in)
A pointer to the raw encoded FLAC data.

dataSize (in)
The size in bytes of `data`.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for the lifetime of the decoder.

See Also
--------
drflac_open()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9505) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

Source: [dr_flac.h:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1089) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816) · [dr_flac.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1120) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816) · [dr_flac.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1098) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816) · [dr_flac.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1101) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816) · [dr_flac.h:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1095) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1120 (dr_flac: drflac_open_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1120) · [LMX adapter: audio.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1816)

<a id="scenario-more_systems_flac_samples"></a>
**Restore four FLAC samples**

Decode a short in-memory FLAC containing mono audio at 8000 Hz. FLAC preserves integer audio samples losslessly.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsFlacSamples:
    return: int
    run:
        @audio\dr_flac\drflac: decoder := audio\dr_flac\drflac_open_memory(@SystemsFixtures\flac[0] length(SystemsFixtures\flac) 0)
        Standard\assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
        [4]short: pcm
        Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
        Standard\assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
        Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
        audio\dr_flac\drflac_close(decoder)
        Standard\puts("FLAC samples = -1000, 0, 1000, 2000")
        return: 0
```

Reading returns −1000, 0, 1000 and 2000; the next read returns zero frames. Close the decoder after checking the end of stream.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.lm3&lang=en&ref=main#line-1)


<a id="method-capi_0aaa806ba95cd1a4"></a>
## `drflac_open_memory_and_read_pcm_frames_f32`

Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@float`.

```c
DRFLAC_API float * drflac_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape [`drflac_open_memory_and_read_pcm_frames_f32`](../audio.lm2#L1888):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12923) · [LMX adapter: audio.lm2:1872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)

Source: [dr_flac.h:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1198) · [LMX adapter: audio.lm2:1872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872) · [dr_flac.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1199) · [LMX adapter: audio.lm2:1872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1199 (dr_flac: drflac_open_memory_and_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1199) · [LMX adapter: audio.lm2:1872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1872)


<a id="method-capi_379b9e7fbd87a999"></a>
## `drflac_open_memory_and_read_pcm_frames_s16`

Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int16`.

```c
DRFLAC_API drflac_int16 * drflac_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int16 *`.

**Call shape [`drflac_open_memory_and_read_pcm_frames_s16`](../audio.lm2#L1848):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12901) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)

Source: [dr_flac.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1195) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832) · [dr_flac.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1196) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1196 (dr_flac: drflac_open_memory_and_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1196) · [LMX adapter: audio.lm2:1832](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1832)


<a id="method-capi_4675971f7bda25b4"></a>
## `drflac_open_memory_and_read_pcm_frames_s32`

Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a block of memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory buffer containing the complete encoded audio stream to decode. † |
| `dataSize` | `size_t` | Length or extent of the data referenced by `data`. † |
| `channels` | `@uint` | Receives the channel count of the decoded FLAC audio. † |
| `sampleRate` | `@uint` | Receives the decoded audio sample rate, in hertz. † |
| `totalPCMFrameCount` | `@drflac_uint64` | Receives the number of PCM frames in the decoded output. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac_int32`.

```c
DRFLAC_API drflac_int32 * drflac_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac_int32 *`.

**Call shape [`drflac_open_memory_and_read_pcm_frames_s32`](../audio.lm2#L1868):**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
```

**Implementation in header:** [dr_flac.h:12879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12879) · [LMX adapter: audio.lm2:1852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)

Source: [dr_flac.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1192) · [LMX adapter: audio.lm2:1852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852) · [dr_flac.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1193) · [LMX adapter: audio.lm2:1852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1193 (dr_flac: drflac_open_memory_and_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1193) · [LMX adapter: audio.lm2:1852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1852)


<a id="method-capi_5d7ff0d83c29226a"></a>
## `drflac_open_memory_with_metadata`

Opens a FLAC decoder from a pre-allocated block of memory and notifies the caller of the metadata chunks (album art, etc.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pData` | `const: @` | [in] A pointer to the raw encoded FLAC data. |
| `dataSize` | `size_t` | [in] The size in bytes of `data`. |
| `onMeta` | `drflac_meta_proc` | [in] The callback to fire for each metadata block. |
| `pUserData` | `@` | [in] A pointer to the user data to pass to the metadata callback. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_memory_with_metadata ( const void * pData , size_t dataSize , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_memory_with_metadata`](../audio.lm2#L1811):**

```lm2
audio\dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pData (in)
A pointer to the raw encoded FLAC data.

dataSize (in)
The size in bytes of `data`.

onMeta (in)
The callback to fire for each metadata block.

pUserData (in)
A pointer to the user data to pass to the metadata callback.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Remarks
-------
Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

See Also
-------
drflac_open_with_metadata()
drflac_open()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9536) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)

Source: [dr_flac.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1122) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1155) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1131) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1134) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1140) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1128) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795) · [dr_flac.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1137) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1155 (dr_flac: drflac_open_memory_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1155) · [LMX adapter: audio.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1795)


<a id="method-capi_c6d3b855e5f36436"></a>
## `drflac_open_relaxed`

Opens a FLAC stream with relaxed validation of the header block.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] The function to call when data needs to be read from the client. |
| `onSeek` | `drflac_seek_proc` | [in] The function to call when the read position of the client data needs to move. |
| `onTell` | `drflac_tell_proc` | [in] The function to call when the read position of the client needs to be queried. |
| `container` | `drflac_container` | [in] Whether or not the FLAC stream is encapsulated using standard FLAC encapsulation or Ogg encapsulation. |
| `pUserData` | `@` | [in] A pointer to application defined data that will be passed to onRead and onSeek. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_relaxed`](../audio.lm2#L1941):**

```lm2
audio\dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

container (in)
Whether or not the FLAC stream is encapsulated using standard FLAC encapsulation or Ogg encapsulation.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead and onSeek.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
The same as drflac_open(), except attempts to open the stream even when a header block is not present.

Because the header is not necessarily available, the caller must explicitly define the container (Native or Ogg). Do not set this to `drflac_container_unknown`
as that is for internal use only.

Opening in relaxed mode will continue reading data from onRead until it finds a valid frame. If a frame is never found it will continue forever. To abort,
force your `onRead` callback to return 0, which dr_flac will use as an indicator that the end of the stream was found.

Use `drflac_open_with_metadata_relaxed()` if you need access to metadata.

</details>

**Implementation in header:** [dr_flac.h:9573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9573) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)

Source: [dr_flac.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-763) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-805) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-778) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-769) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-772) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-775) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-784) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923) · [dr_flac.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-781) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:805 (dr_flac: drflac_open_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-805) · [LMX adapter: audio.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1923)


<a id="method-capi_9705b14678078375"></a>
## `drflac_open_with_metadata`

Opens a FLAC decoder and notifies the caller of the metadata chunks (album art, etc.).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | [in] The function to call when data needs to be read from the client. |
| `onSeek` | `drflac_seek_proc` | [in] The function to call when the read position of the client data needs to move. |
| `onTell` | `drflac_tell_proc` | [in] The function to call when the read position of the client needs to be queried. |
| `onMeta` | `drflac_meta_proc` | [in] The function to call for every metadata block. |
| `pUserData` | `@` | [in] A pointer to application defined data that will be passed to onRead, onSeek and onMeta. |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | [in] A pointer to application defined callbacks for managing memory allocations. |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_with_metadata ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_with_metadata`](../audio.lm2#L1964):**

```lm2
audio\dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

onMeta (in)
The function to call for every metadata block.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead, onSeek and onMeta.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
Close the decoder with `drflac_close()`.

`pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

This is slower than `drflac_open()`, so avoid this one if you don't need metadata. Internally, this will allocate and free memory on the heap for every
metadata block except for STREAMINFO and PADDING blocks.

The caller is notified of the metadata via the `onMeta` callback. All metadata blocks will be handled before the function returns. This callback takes a
pointer to a `drflac_metadata` object which is a union containing the data of all relevant metadata blocks. Use the `type` member to discriminate against
the different metadata types.

The STREAMINFO block must be present for this to succeed. Use `drflac_open_with_metadata_relaxed()` to open a FLAC stream where the header may not be present.

Note that this will behave inconsistently with `drflac_open()` if the stream is an Ogg encapsulated stream and a metadata block is corrupted. This is due to
the way the Ogg stream recovers from corrupted pages. When `drflac_open_with_metadata()` is being used, the open routine will try to read the contents of the
metadata block, whereas `drflac_open()` will simply seek past it (for the sake of efficiency). This inconsistency can result in different samples being
returned depending on whether or not the stream is being opened with metadata.

Seek Also
---------
drflac_open_file_with_metadata()
drflac_open_memory_with_metadata()
drflac_open()
drflac_close()

</details>

**Implementation in header:** [dr_flac.h:9578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9578) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)

Source: [dr_flac.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-807) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-865) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-822) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-813) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-816) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-819) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-828) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946) · [dr_flac.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-825) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:865 (dr_flac: drflac_open_with_metadata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-865) · [LMX adapter: audio.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1946)


<a id="method-capi_5c14b0e462217f26"></a>
## `drflac_open_with_metadata_relaxed`

The same as drflac_open_with_metadata(), except attempts to open the stream even when a header block is not present.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Callback that reads encoded stream bytes and returns the number actually read. † |
| `onSeek` | `drflac_seek_proc` | Callback that changes the byte position in the underlying stream. † |
| `onTell` | `drflac_tell_proc` | Callback that reports the current byte position in the underlying stream. † |
| `onMeta` | `drflac_meta_proc` | Callback receiving the metadata records found while opening the stream. † |
| `container` | `drflac_container` | Container format expected for headerless/recoverable FLAC input, such as native FLAC or Ogg encapsulation. † |
| `pUserData` | `@` | Application-defined context associated with this operation or object. † |
| `pAllocationCallbacks` | `const: @drflac_allocation_callbacks` | Allocation, reallocation and release callbacks together with their application context. † |

**LMX result type:** `@drflac`.

```c
DRFLAC_API drflac * drflac_open_with_metadata_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape [`drflac_open_with_metadata_relaxed`](../audio.lm2#L1990):**

```lm2
audio\dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
```

<details>
<summary>Details from the library documentation</summary>

See Also
--------
drflac_open_with_metadata()
drflac_open_relaxed()

</details>

**Implementation in header:** [dr_flac.h:9582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-9582) · [LMX adapter: audio.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)

Source: [dr_flac.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-867) · [LMX adapter: audio.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969) · [dr_flac.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-875) · [LMX adapter: audio.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:875 (dr_flac: drflac_open_with_metadata_relaxed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-875) · [LMX adapter: audio.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1969)


<a id="method-capi_3be7058dbe806c2e"></a>
## `drflac_read_pcm_frames_f32`

Reads sample data from the given FLAC decoder, output as interleaved 32-bit floating point PCM.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFlac` | `@drflac` | [in] The decoder. |
| `framesToRead` | `drflac_uint64` | [in] The number of PCM frames to read. |
| `pBufferOut` | `@float` | [out] A pointer to the buffer that will receive the decoded samples. |

**LMX result type:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_f32 ( drflac * pFlac , drflac_uint64 framesToRead , float * pBufferOut )
```

**Native result:** `drflac_uint64`.

**Call shape [`drflac_read_pcm_frames_f32`](../audio.lm2#L2187):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

Note that this should be considered lossy due to the nature of floating point numbers not being able to exactly represent every possible number.

</details>

**Implementation in header:** [dr_flac.h:12530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12530) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)

Source: [dr_flac.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-963) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177) · [dr_flac.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-990) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177) · [dr_flac.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-972) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177) · [dr_flac.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-975) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177) · [dr_flac.h:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-969) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:990 (dr_flac: drflac_read_pcm_frames_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-990) · [LMX adapter: audio.lm2:2177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2177)


<a id="method-capi_155ab251e562252f"></a>
## `drflac_read_pcm_frames_s16`

Reads sample data from the given FLAC decoder, output as interleaved signed 16-bit PCM.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFlac` | `@drflac` | [in] The decoder. |
| `framesToRead` | `drflac_uint64` | [in] The number of PCM frames to read. |
| `pBufferOut` | `@drflac_int16` | [out] A pointer to the buffer that will receive the decoded samples. |

**LMX result type:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s16 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int16 * pBufferOut )
```

**Native result:** `drflac_uint64`.

**Call shape [`drflac_read_pcm_frames_s16`](../audio.lm2#L2157):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

Note that this is lossy for streams where the bits per sample is larger than 16.

</details>

**Implementation in header:** [dr_flac.h:11584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-11584) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)

Source: [dr_flac.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-934) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147) · [dr_flac.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-961) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147) · [dr_flac.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-943) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147) · [dr_flac.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-946) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147) · [dr_flac.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-940) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:961 (dr_flac: drflac_read_pcm_frames_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-961) · [LMX adapter: audio.lm2:2147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2147)


<a id="method-capi_693467a90ba19824"></a>
## `drflac_read_pcm_frames_s32`

Reads sample data from the given FLAC decoder, output as interleaved signed 32-bit PCM.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFlac` | `@drflac` | [in] The decoder. |
| `framesToRead` | `drflac_uint64` | [in] The number of PCM frames to read. |
| `pBufferOut` | `@drflac_int32` | [out] A pointer to the buffer that will receive the decoded samples. |

**LMX result type:** `drflac_uint64`.

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s32 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int32 * pBufferOut )
```

**Native result:** `drflac_uint64`.

**Call shape [`drflac_read_pcm_frames_s32`](../audio.lm2#L2172):**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

</details>

**Implementation in header:** [dr_flac.h:10610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-10610) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)

Source: [dr_flac.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-906) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162) · [dr_flac.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-931) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162) · [dr_flac.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-915) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162) · [dr_flac.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-918) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162) · [dr_flac.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-912) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:931 (dr_flac: drflac_read_pcm_frames_s32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-931) · [LMX adapter: audio.lm2:2162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2162)


<a id="method-capi_f08afdc52770e901"></a>
## `drflac_seek_to_pcm_frame`

Seeks to the PCM frame at the given index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pFlac` | `@drflac` | [in] The decoder. |
| `pcmFrameIndex` | `drflac_uint64` | [in] The index of the PCM frame to seek to. See notes below. |

**LMX result type:** `drflac_bool32`.

```c
DRFLAC_API drflac_bool32 drflac_seek_to_pcm_frame ( drflac * pFlac , drflac_uint64 pcmFrameIndex )
```

**Native result:** `drflac_bool32`.

**Call shape [`drflac_seek_to_pcm_frame`](../audio.lm2#L2142):**

```lm2
audio\dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
```

<details>
<summary>Details from the library documentation</summary>

Parameters
----------
pFlac (in)
The decoder.

pcmFrameIndex (in)
The index of the PCM frame to seek to. See notes below.

Return Value
-------------
`DRFLAC_TRUE` if successful; `DRFLAC_FALSE` otherwise.

</details>

**Implementation in header:** [dr_flac.h:12578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-12578) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)

Source: [dr_flac.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-992) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134) · [dr_flac.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1009) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134) · [dr_flac.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-998) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134) · [dr_flac.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1001) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:1009 (dr_flac: drflac_seek_to_pcm_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1009) · [LMX adapter: audio.lm2:2134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2134)


<a id="method-capi_6c7fa1baa53efea3"></a>
## `drflac_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMajor` | `@drflac_uint32` | Receives the major component of the library version. † |
| `pMinor` | `@drflac_uint32` | Receives the minor component of the library version. † |
| `pRevision` | `@drflac_uint32` | Receives the revision component of the library version. † |

```c
DRFLAC_API void drflac_version ( drflac_uint32 * pMajor , drflac_uint32 * pMinor , drflac_uint32 * pRevision )
```

**Native result:** `void`.

**Call shape [`drflac_version`](../audio.lm2#L2249):**

```lm2
audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
```

**Implementation in header:** [dr_flac.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1656) · [LMX adapter: audio.lm2:2243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)

Source: [dr_flac.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-215) · [LMX adapter: audio.lm2:2243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:215 (dr_flac: drflac_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-215) · [LMX adapter: audio.lm2:2243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2243)


<a id="method-capi_c0e6c38a3e9ff2aa"></a>
## `drflac_version_string`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
DRFLAC_API const char * drflac_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`drflac_version_string`](../audio.lm2#L2228):**

```lm2
audio\dr_flac\drflac_version_string()
```

<a id="worked-capi_c0e6c38a3e9ff2aa"></a>
**LMX example · `drflac_version_string`**

Save the address returned by `drflac_version_string` and check it before accessing the data.

```lm2
const: @char: address := audio\dr_flac\drflac_version_string()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [dr_flac.h:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-1671) · [LMX adapter: audio.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)

Source: [dr_flac.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-216) · [LMX adapter: audio.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: FLAC](https://en.wikipedia.org/wiki/FLAC) · [C source: dr_flac.h:216 (dr_flac: drflac_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=en#line-216) · [LMX adapter: audio.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-2223)
