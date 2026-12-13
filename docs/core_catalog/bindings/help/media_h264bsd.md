# media:h264bsd — method reference

Pinned source version: `42bcb5d753ad86d84903354bf3c68423c28adb7b`. License: Apache-2.0 AND MIT.

<a id="example"></a>
## LMX example · `h264bsdCountLeadingZeros`

The eight-bit code word `00000001` has value 1. Supply length 8 as well to preserve its leading zeros.

```lm2
LeadingZeros:
    return: video\h264bsd\u32
    run:
        video\h264bsd\u32: word := 1
        video\h264bsd\u32: bitCount := 8
        return: video\h264bsd\h264bsdCountLeadingZeros(word bitCount)
```

Seven zeros precede the first set bit. The same value in a four-bit word would have three leading zeros.

[`h264bsdCountLeadingZeros`](#method-capi_d95083c99fbd0633)

## Practical examples

- [Read three numbers from an H.264 bitstream](#scenario-more_systems_h264_golomb)

## Function examples

[`h264bsdNumMbPart`](#worked-capi_8c122af9a1d95035) · [`h264bsdPicWidth`](#worked-capi_6d5be7998ad2af01)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_964cfbb9c1c94a4c"></a>
## `abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `i32` | Signed integer whose absolute value is requested. † |

**LMX result type:** `i32`.

```c
i32 abs ( i32 a )
```

**Native result:** `i32`.

**Call shape [`abs`](../video.lm2#L64):**

```lm2
video\h264bsd\abs(input_a)
```

Source: [h264bsd_util.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-178) · [LMX adapter: video.lm2:59](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-59)

**Further reading:** [DevDocs: abs (related C operation)](https://devdocs.io/c/numeric/math/abs) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_cd69c1cba3d2e1c3"></a>
## `clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `i32` | Lower bound of the permitted value interval. † |
| `y` | `i32` | Upper bound of the permitted value interval. † |
| `z` | `i32` | Value to clamp between the lower and upper bounds. † |

**LMX result type:** `i32`.

```c
i32 clip ( i32 x , i32 y , i32 z )
```

**Native result:** `i32`.

**Call shape [`clip`](../video.lm2#L75):**

```lm2
video\h264bsd\clip(input_x input_y input_z)
```

Source: [h264bsd_util.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-179) · [LMX adapter: video.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-68)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_30389ad9f77b4304"></a>
## `h264bsdActivateParamSets`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `ppsId` | `u32` | Picture-parameter-set identifier selecting the PPS and its associated sequence parameters. † |
| `isIdr` | `u32` | Flag indicating an instantaneous-decoder-refresh picture that resets reference-picture dependencies. † |

**LMX result type:** `u32`.

```c
u32 h264bsdActivateParamSets ( storage_t * pStorage , u32 ppsId , u32 isIdr )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      non-existing or invalid param set combination,
trying to change SPS with non-IDR picture
MEMORY_ALLOCATION_ERROR     failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdActivateParamSets`](../video.lm2#L787):**

```lm2
video\h264bsd\h264bsdActivateParamSets(input_pStorage input_ppsId input_isIdr)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdActivateParamSets

Functional description:
Activate certain SPS/PPS combination. This function shall be
called in the beginning of each picture. Picture parameter set
can be changed as wanted, but sequence parameter set may only be
changed when the starting picture is an IDR picture.

When new SPS is activated the function allocates memory for
macroblock storages and slice group map and (re-)initializes the
decoded picture buffer. If this is not the first activation the old
allocations are freed and FreeDpb called before new allocations.

Inputs:
pStorage        pointer to storage data structure
ppsId           identifies the PPS to be activated, SPS id obtained
from the PPS
isIdr           flag to indicate if the picture is an IDR picture

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-297)

Source: [h264bsd_storage.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-265) · [h264bsd_storage.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-164) · [LMX adapter: video.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-774)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_5951aef988d939ad"></a>
## `h264bsdAlloc`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@storage_t`.

```c
storage_t * h264bsdAlloc ( )
```

**Native result:** `storage_t *`.

**Call form `h264bsdAlloc`:** C99 f() does not establish the argument contract

**C implementation:** [h264bsd_decoder.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1110)

Source: [h264bsd_decoder.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-88) · [LMX description: media_h264bsd.lmx:77](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=en#line-77)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:88 (h264bsd: h264bsdAlloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-88) · [LMX description: media_h264bsd.lmx:77](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=en#line-77)


<a id="method-capi_c493a317820c48d2"></a>
## `h264bsdAllocateDpbImage`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

**LMX result type:** `@u8`.

```c
u8 * h264bsdAllocateDpbImage ( dpbStorage_t * dpb )
```

**Result:** pointer to memory area for the image

------------------------------------------------------------------------------

**Call shape [`h264bsdAllocateDpbImage`](../video.lm2#L1655):**

```lm2
video\h264bsd\h264bsdAllocateDpbImage(input_dpb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdAllocateDpbImage

Functional description:
function to allocate memory for a image. This function does not
really allocate any memory but reserves one of the buffer
positions for decoding of current picture

</details>

**C implementation:** [h264bsd_dpb.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-878)

Source: [h264bsd_dpb.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-863) · [h264bsd_dpb.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-120) · [LMX adapter: video.lm2:1647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1647)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:120 (h264bsd: h264bsdAllocateDpbImage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-120) · [LMX adapter: video.lm2:1647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1647)


<a id="method-capi_579f9a88f15a1e05"></a>
## `h264bsdCheckAccessUnitBoundary`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strm` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `nuNext` | `@nalUnit_t` | Parsed NAL header of the next unit, used to determine whether a new access unit begins. † |
| `storage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `accessUnitBoundaryFlag` | `@u32` | Receives whether the next NAL unit begins a new access unit. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckAccessUnitBoundary ( strmData_t * strm , nalUnit_t * nuNext , storage_t * storage , u32 * accessUnitBoundaryFlag )
```

**Result:** HANTRO_OK           success
HANTRO_NOK          failure, invalid stream data
PARAM_SET_ERROR     invalid param set usage

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckAccessUnitBoundary`](../video.lm2#L877):**

```lm2
video\h264bsd\h264bsdCheckAccessUnitBoundary(input_strm input_nuNext input_storage input_accessUnitBoundaryFlag)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckAccessUnitBoundary

Functional description:
Check if next NAL unit starts a new access unit. Following
conditions specify start of a new access unit:

-NAL unit types 6-11, 13-18 (e.g. SPS, PPS)

following conditions checked only for slice NAL units, values
compared to ones obtained from previous slice:

-NAL unit type differs (slice / IDR slice)
-frame_num differs
-nal_ref_idc differs and one of the values is 0
-POC information differs
-both are IDR slices and idr_pic_id differs

Inputs:
strm        pointer to stream data structure
nuNext      pointer to NAL unit structure
storage     pointer to storage structure

Outputs:
accessUnitBoundaryFlag  the result is stored here, TRUE for
access unit boundary, FALSE otherwise

</details>

**C implementation:** [h264bsd_storage.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-626)

Source: [h264bsd_storage.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-591) · [h264bsd_storage.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-168) · [LMX adapter: video.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-863)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_0db8ed298694531d"></a>
## `h264bsdCheckDeltaPicOrderCnt`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |
| `picOrderPresentFlag` | `u32` | Picture-parameter-set flag controlling the presence of the second picture-order-count delta. † |
| `deltaPicOrderCnt` | `@i32` | Receives the picture-order-count delta values peeked from the slice header. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckDeltaPicOrderCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 picOrderPresentFlag , i32 * deltaPicOrderCnt )
```

**Result:** HANTRO_OK               success
HANTRO_NOK              invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckDeltaPicOrderCnt`](../video.lm2#L967):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCnt(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderPresentFlag input_deltaPicOrderCnt)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckDeltaPicOrderCnt

Functional description:
Peek values delta_pic_order_cnt[0] and delta_pic_order_cnt[1]
from the slice header. Function does not modify current stream
positions but copies the stream data structure to tmp structure
which is used while accessing stream data.

Inputs:
pStrmData               pointer to stream data structure
pSeqParamSet            pointer to active SPS
nalUnitType             type of the current NAL unit
picOrderPresentFlag     flag indicating if delta_pic_order_cnt[1]
is present in the stream

Outputs:
deltaPicOrderCnt        values are stored here

</details>

**C implementation:** [h264bsd_slice_header.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1158)

Source: [h264bsd_slice_header.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1132) · [h264bsd_slice_header.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-166) · [LMX adapter: video.lm2:950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-950)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1174148e5fbc6891"></a>
## `h264bsdCheckDeltaPicOrderCntBottom`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |
| `deltaPicOrderCntBottom` | `@i32` | Receives the bottom-field picture-order-count delta from the slice header. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckDeltaPicOrderCntBottom ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , i32 * deltaPicOrderCntBottom )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckDeltaPicOrderCntBottom`](../video.lm2#L926):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(input_pStrmData input_pSeqParamSet input_nalUnitType input_deltaPicOrderCntBottom)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckDeltaPicOrderCntBottom

Functional description:
Peek value of delta_pic_order_cnt_bottom from the slice header.
Function does not modify current stream positions but copies the
stream data structure to tmp structure which is used while
accessing stream data.

Inputs:
pStrmData       pointer to stream data structure
pSeqParamSet    pointer to active SPS
nalUnitType     type of the current NAL unit

Outputs:
deltaPicOrderCntBottom  value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1051)

Source: [h264bsd_slice_header.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1027) · [h264bsd_slice_header.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-160) · [LMX adapter: video.lm2:912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-912)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_81591d8beefe24c3"></a>
## `h264bsdCheckFrameNum`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `maxFrameNum` | `u32` | Frame-number modulus defining the coded frame-number range and wraparound. † |
| `frameNum` | `@u32` | Receives the frame number peeked from the slice header. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckFrameNum ( strmData_t * pStrmData , u32 maxFrameNum , u32 * frameNum )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckFrameNum`](../video.lm2#L1186):**

```lm2
video\h264bsd\h264bsdCheckFrameNum(input_pStrmData input_maxFrameNum input_frameNum)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckFrameNum

Functional description:
Peek value of frame_num from the slice header. Function does not
modify current stream positions but copies the stream data
structure to tmp structure which is used while accessing stream
data.

Inputs:
pStrmData       pointer to stream data structure
maxFrameNum

Outputs:
frameNum        value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-791)

Source: [h264bsd_slice_header.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-768) · [h264bsd_slice_header.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-143) · [LMX adapter: video.lm2:1174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_854002bebf34e96e"></a>
## `h264bsdCheckGapsInFrameNum`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `frameNum` | `u32` | Current frame number checked for a gap relative to prior reference pictures. † |
| `isRefPic` | `u32` | Flag indicating whether the current picture is used as a reference. † |
| `gapsAllowed` | `u32` | Sequence-parameter flag permitting missing frame numbers. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckGapsInFrameNum ( dpbStorage_t * dpb , u32 frameNum , u32 isRefPic , u32 gapsAllowed )
```

**Result:** HANTRO_OK   success
HANTRO_NOK  error in sliding window reference picture marking or
frameNum equal to previous reference frame used for
a reference picture

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckGapsInFrameNum`](../video.lm2#L241):**

```lm2
video\h264bsd\h264bsdCheckGapsInFrameNum(input_dpb input_frameNum input_isRefPic input_gapsAllowed)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckGapsInFrameNum

Functional description:
Function to check gaps in frame_num and generate non-existing
(short term) reference pictures if necessary. This function should
be called only for non-IDR pictures.

Inputs:
dpb         pointer to dpb data structure
frameNum    frame number of the current picture
isRefPic    flag to indicate if current picture is a reference or
non-reference picture
gapsAllowed Flag which indicates active SPS stance on whether
to allow gaps

Outputs:
dpb         'buffer' possibly modified by inserting non-existing
pictures with sliding window marking process

</details>

**C implementation:** [h264bsd_dpb.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1245)

Source: [h264bsd_dpb.c:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1216) · [h264bsd_dpb.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-140) · [LMX adapter: video.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:140 (h264bsd: h264bsdCheckGapsInFrameNum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-140) · [LMX adapter: video.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-228)


<a id="method-capi_6db9ea50442da3cf"></a>
## `h264bsdCheckIdrPicId`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `maxFrameNum` | `u32` | Frame-number modulus defining the coded frame-number range and wraparound. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |
| `idrPicId` | `@u32` | Receives the instantaneous-decoder-refresh picture identifier from the slice header. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckIdrPicId ( strmData_t * pStrmData , u32 maxFrameNum , nalUnitType_e nalUnitType , u32 * idrPicId )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckIdrPicId`](../video.lm2#L1169):**

```lm2
video\h264bsd\h264bsdCheckIdrPicId(input_pStrmData input_maxFrameNum input_nalUnitType input_idrPicId)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckIdrPicId

Functional description:
Peek value of idr_pic_id from the slice header. Function does not
modify current stream positions but copies the stream data
structure to tmp structure which is used while accessing stream
data.

Inputs:
pStrmData       pointer to stream data structure
maxFrameNum     max frame number from active SPS
nalUnitType     type of the current NAL unit

Outputs:
idrPicId        value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-866)

Source: [h264bsd_slice_header.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-842) · [h264bsd_slice_header.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-148) · [LMX adapter: video.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e9dd66b725dd4ab7"></a>
## `h264bsdCheckPicOrderCntLsb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |
| `picOrderCntLsb` | `@u32` | Receives the coded least-significant part of the picture-order count. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckPicOrderCntLsb ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 * picOrderCntLsb )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckPicOrderCntLsb`](../video.lm2#L945):**

```lm2
video\h264bsd\h264bsdCheckPicOrderCntLsb(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderCntLsb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckPicOrderCntLsb

Functional description:
Peek value of pic_order_cnt_lsb from the slice header. Function
does not modify current stream positions but copies the stream
data structure to tmp structure which is used while accessing
stream data.

Inputs:
pStrmData       pointer to stream data structure
pSeqParamSet    pointer to active SPS
nalUnitType     type of the current NAL unit

Outputs:
picOrderCntLsb  value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-951)

Source: [h264bsd_slice_header.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-927) · [h264bsd_slice_header.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-154) · [LMX adapter: video.lm2:931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_cf139f0a061b16fd"></a>
## `h264bsdCheckPpsId`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `ppsId` | `@u32` | Receives the picture-parameter-set identifier referenced by the slice. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckPpsId ( strmData_t * pStrmData , u32 * ppsId )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckPpsId`](../video.lm2#L1062):**

```lm2
video\h264bsd\h264bsdCheckPpsId(input_pStrmData input_ppsId)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdCheckPpsId

Functional description:
Peek value of pic_parameter_set_id from the slice header. Function
does not modify current stream positions but copies the stream
data structure to tmp structure which is used while accessing
stream data.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
picParamSetId   value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-731)

Source: [h264bsd_slice_header.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-709) · [h264bsd_slice_header.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-141) · [LMX adapter: video.lm2:1052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1052)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fefd7a42662d0e33"></a>
## `h264bsdCheckPriorPicsFlag`

lint -e715 disable lint info nalUnitType not referenced

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `noOutputOfPriorPicsFlag` | `@u32` | Receives the flag suppressing output of pictures preceding the refresh picture. † |
| `pStrmData` | `const: @strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `const: @seqParamSet_t` | H.264 sequence parameter set. † |
| `pPicParamSet` | `const: @picParamSet_t` | H.264 picture parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckPriorPicsFlag ( u32 * noOutputOfPriorPicsFlag , const strmData_t * pStrmData , const seqParamSet_t * pSeqParamSet , const picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType )
```

**Native result:** `u32`.

**Call shape [`h264bsdCheckPriorPicsFlag`](../video.lm2#L1206):**

```lm2
video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
```

**C implementation:** [h264bsd_slice_header.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1400)

Source: [h264bsd_slice_header.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1399) · [h264bsd_slice_header.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-180) · [LMX adapter: video.lm2:1191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1191)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7b562c93a5e8138e"></a>
## `h264bsdCheckRedundantPicCnt`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |
| `redundantPicCnt` | `@u32` | Receives the redundant-picture count from the slice header. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckRedundantPicCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType , u32 * redundantPicCnt )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckRedundantPicCnt`](../video.lm2#L988):**

```lm2
video\h264bsd\h264bsdCheckRedundantPicCnt(input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType input_redundantPicCnt)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckRedundantPicCnt

Functional description:
Peek value of redundant_pic_cnt from the slice header. Function
does not modify current stream positions but copies the stream
data structure to tmp structure which is used while accessing
stream data.

Inputs:
pStrmData       pointer to stream data structure
pSeqParamSet    pointer to active SPS
pPicParamSet    pointer to active PPS
nalUnitType     type of the current NAL unit

Outputs:
redundantPicCnt value is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1262)

Source: [h264bsd_slice_header.c:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1237) · [h264bsd_slice_header.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-173) · [LMX adapter: video.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-972)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_90e7a9011b0c9f94"></a>
## `h264bsdCheckValidParamSets`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckValidParamSets ( storage_t * pStorage )
```

**Result:** 1       at least one valid SPS/PPS combination found
0       no valid param set combinations found

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckValidParamSets`](../video.lm2#L1716):**

```lm2
video\h264bsd\h264bsdCheckValidParamSets(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdCheckValidParamSets

Functional description:
Check if any valid parameter set combinations (SPS/PPS) exists.

Inputs:
pStorage    pointer to storage structure

</details>

**C implementation:** [h264bsd_decoder.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-864)

Source: [h264bsd_decoder.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-847) · [h264bsd_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-82) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:82 (h264bsd: h264bsdCheckValidParamSets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-82) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_6088d056e53aaeea"></a>
## `h264bsdClearMbLayer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMbLayer` | `@macroblockLayer_t` | Macroblock-layer records whose per-block decoding data is cleared. † |
| `size` | `u32` | Number of bytes in the macroblock-layer memory region to clear. † |

**LMX result type:** `u32`.

```c
u32 h264bsdClearMbLayer ( macroblockLayer_t * pMbLayer , u32 size )
```

**Native result:** `u32`.

**Call shape [`h264bsdClearMbLayer`](../video.lm2#L390):**

```lm2
video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
```

Source: [h264bsd_macroblock_layer.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-208) · [LMX adapter: video.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6bc174804c2ab2a4"></a>
## `h264bsdCompareSeqParamSets`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSps1` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `pSps2` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCompareSeqParamSets ( seqParamSet_t * pSps1 , seqParamSet_t * pSps2 )
```

**Native result:** `u32`.

**Call shape [`h264bsdCompareSeqParamSets`](../video.lm2#L1703):**

```lm2
video\h264bsd\h264bsdCompareSeqParamSets(input_pSps1 input_pSps2)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdCompareSeqParamSets

Functional description:
Compare two sequence parameter sets.

Inputs:
pSps1   pointer to a sequence parameter set
pSps2   pointer to another sequence parameter set

Outputs:
0       sequence parameter sets are equal
1       otherwise

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_seq_param_set.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-509)

Source: [h264bsd_seq_param_set.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-492) · [h264bsd_seq_param_set.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=en#line-84) · [LMX adapter: video.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1696)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c7d4a661db36e98d"></a>
## `h264bsdComputeSliceGroupMap`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `sliceGroupChangeCycle` | `u32` | Slice-group change-cycle value controlling the current dynamic slice-group map. † |

```c
void h264bsdComputeSliceGroupMap ( storage_t * pStorage , u32 sliceGroupChangeCycle )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdComputeSliceGroupMap`](../video.lm2#L769):**

```lm2
video\h264bsd\h264bsdComputeSliceGroupMap(input_pStorage input_sliceGroupChangeCycle)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdComputeSliceGroupMap

Functional description:
Compute slice group map. Just call h264bsdDecodeSliceGroupMap with
appropriate parameters.

Inputs:
pStorage                pointer to storage structure
sliceGroupChangeCycle

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-576)

Source: [h264bsd_storage.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-556) · [h264bsd_storage.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-165) · [LMX adapter: video.lm2:761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-761)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_01075c0dd3ed3069"></a>
## `h264bsdConceal`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `currImage` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `sliceType` | `u32` | Coded slice category selecting intra/inter decoding or concealment behaviour. † |

**LMX result type:** `u32`.

```c
u32 h264bsdConceal ( storage_t * pStorage , image_t * currImage , u32 sliceType )
```

**Result:** HANTRO_OK

------------------------------------------------------------------------------

**Call shape [`h264bsdConceal`](../video.lm2#L594):**

```lm2
video\h264bsd\h264bsdConceal(input_pStorage input_currImage input_sliceType)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdConceal

Functional description:
Perform error concealment for a picture. Two types of concealment
is performed based on sliceType:
1) copy from previous picture for P-slices.
2) concealment from neighbour pixels for I-slices

I-type concealment is based on ideas presented by Jarno Tulkki.
The concealment algorithm determines frequency domain coefficients
from the neighbour pixels, applies integer transform (the same
transform used in the residual processing) and uses the results as
pixel values for concealed macroblocks. Transform produces 4x4
array and one pixel value has to be used for 4x4 luma blocks and
2x2 chroma blocks.

Similar concealment is performed for whole picture (the choise
of the type is based on last successfully decoded slice header of
the picture but it is handled by the calling function). It is
acknowledged that this may result in wrong type of concealment
when a picture contains both types of slices. However,
determination of slice type macroblock-by-macroblock cannot
be done due to the fact that it is impossible to know to which
slice each corrupted (not successfully decoded) macroblock
belongs.

The error concealment is started by searching the first propoerly
decoded macroblock and concealing the row containing the macroblock
in question. After that all macroblocks above the row in question
are concealed. Finally concealment of rows below is performed.
The order of concealment for 4x4 picture where macroblock 9 is the
first properly decoded one is as follows (properly decoded
macroblocks marked with 'x', numbers indicating the order of
concealment):

4  6  8 10
3  5  7  9
1  x  x  2
11 12 13 14

If all macroblocks of the picture are lost, the concealment is
copy of previous picture for P-type and setting the image to
constant gray (pixel value 128) for I-type.

Concealment sets quantization parameter of the concealed
macroblocks to value 40 and macroblock type to intra to enable
deblocking filter to smooth the edges of the concealed areas.

Inputs:
pStorage        pointer to storage structure
currImage       pointer to current image structure
sliceType       type of the slice

Outputs:
currImage       concealed macroblocks will be written here

</details>

**C implementation:** [h264bsd_conceal.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=en#line-124)

Source: [h264bsd_conceal.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=en#line-61) · [h264bsd_conceal.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.h&lang=en#line-52) · [LMX adapter: video.lm2:583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_98a5337727438e35"></a>
## `h264bsdConvertToBGRA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `u32` | Width in pixels of the source YCbCr image. † |
| `height` | `u32` | Height in pixels of the source YCbCr image. † |
| `data` | `@u8` | Decoded planar YCbCr 4:2:0 samples to convert to the requested packed colour format. † |
| `pOutput` | `@u32` | Storage for the result produced by the operation. † |

```c
void h264bsdConvertToBGRA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToBGRA`](../video.lm2#L1514):**

```lm2
video\h264bsd\h264bsdConvertToBGRA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdConvertToBGRA

Functional description:
Convert decoded image data BGRA format.
BGRA is the color format most commonly used by Windows.
BGRA format uses u32 pixels where the MSB is alpha.
Note* While this function is available, it is not heavily optimized.
If possible, you should use decoded image data directly.
This function should only be used when there is no other way to get BGRA data.

Inputs:
width       width of the image in pixels
height      height of the image in pixels
data        pointer to decoded image data

Outputs:
pOutput     pointer to the buffer where the BGRA data will be written

</details>

**C implementation:** [h264bsd_decoder.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1244)

Source: [h264bsd_decoder.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1219) · [h264bsd_decoder.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-92) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:92 (h264bsd: h264bsdConvertToBGRA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-92) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)


<a id="method-capi_264231cb63c00539"></a>
## `h264bsdConvertToRGBA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `u32` | Width in pixels of the source YCbCr image. † |
| `height` | `u32` | Height in pixels of the source YCbCr image. † |
| `data` | `@u8` | Decoded planar YCbCr 4:2:0 samples to convert to the requested packed colour format. † |
| `pOutput` | `@u32` | Storage for the result produced by the operation. † |

```c
void h264bsdConvertToRGBA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToRGBA`](../video.lm2#L1524):**

```lm2
video\h264bsd\h264bsdConvertToRGBA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdConvertToRGBA

Functional description:
Convert decoded image data RGBA format.
RGBA is the color format most commonly used by OpenGL.
RGBA format uses u32 pixels where the MSB is alpha.
Note* While this function is available, it is not heavily optimized.
If possible, you should use decoded image data directly.
This function should only be used when there is no other way to get RGBA data.

Inputs:
width       width of the image in pixels
height      height of the image in pixels
data        pointer to decoded image data

Outputs:
pOutput     pointer to the buffer where the RGBA data will be written

</details>

**C implementation:** [h264bsd_decoder.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1163)

Source: [h264bsd_decoder.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1138) · [h264bsd_decoder.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-91) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:91 (h264bsd: h264bsdConvertToRGBA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-91) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)


<a id="method-capi_29584b41e7b9e2a0"></a>
## `h264bsdConvertToYCbCrA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `u32` | Width in pixels of the source YCbCr image. † |
| `height` | `u32` | Height in pixels of the source YCbCr image. † |
| `data` | `@u8` | Decoded planar YCbCr 4:2:0 samples to convert to the requested packed colour format. † |
| `pOutput` | `@u32` | Storage for the result produced by the operation. † |

```c
void h264bsdConvertToYCbCrA ( u32 width , u32 height , u8 * data , u32 * pOutput )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToYCbCrA`](../video.lm2#L1534):**

```lm2
video\h264bsd\h264bsdConvertToYCbCrA(input_width input_height input_data input_pOutput)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdConvertToYCbCrA

Functional description:
Convert decoded image data YCbCrA format.
YCbCrA is a 4:4:4 format that uses u32 pixels where the MSB is alpha.
Note* While this function is available, it is not heavily optimized.
If possible, you should use decoded image data directly.
This function should only be used when there is no other way to get YCbCrA data.

Inputs:
width       width of the image in pixels
height      height of the image in pixels
data        pointer to decoded image data

Outputs:
pOutput     pointer to the buffer where the YCbCrA data will be written

</details>

**C implementation:** [h264bsd_decoder.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1324)

Source: [h264bsd_decoder.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1300) · [h264bsd_decoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-93) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:93 (h264bsd: h264bsdConvertToYCbCrA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-93) · [LMX adapter: video.lm2:1503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1503)


<a id="method-capi_d95083c99fbd0633"></a>
## `h264bsdCountLeadingZeros`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `u32` | Bit pattern whose most significant zero run is counted within the selected width. † |
| `length` | `u32` | Number of low-order bits forming the inspected bit field, at most 32. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCountLeadingZeros ( u32 value , u32 length )
```

**Result:** number of leading zeros in the code word

------------------------------------------------------------------------------

**Call shape [`h264bsdCountLeadingZeros`](../video.lm2#L2022):**

```lm2
video\h264bsd\h264bsdCountLeadingZeros(input_value input_length)
```

<details>
<summary>Details from the library documentation</summary>

5.1  Function: h264bsdCountLeadingZeros

Functional description:
Count leading zeros in a code word. Code word is assumed to be
right-aligned, last bit of the code word in the lsb of the value.

Inputs:
value   code word
length  number of bits in the code word

Outputs:
none

</details>

**C implementation:** [h264bsd_util.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-81)

Source: [h264bsd_util.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-61) · [h264bsd_util.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-166) · [LMX adapter: video.lm2:2013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-2013)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_439d7a02394763d4"></a>
## `h264bsdCroppingParams`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `croppingFlag` | `@u32` | Receives whether the active sequence parameters specify picture cropping. † |
| `left` | `@u32` | Receives the left cropping offset in pixels. † |
| `width` | `@u32` | Receives the cropped image width in pixels. † |
| `top` | `@u32` | Receives the top cropping offset in pixels. † |
| `height` | `@u32` | Receives the cropped image height in pixels. † |

```c
void h264bsdCroppingParams ( storage_t * pStorage , u32 * croppingFlag , u32 * left , u32 * width , u32 * top , u32 * height )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdCroppingParams`](../video.lm2#L709):**

```lm2
video\h264bsd\h264bsdCroppingParams(input_pStorage input_croppingFlag input_left input_width input_top input_height)
```

<details>
<summary>Details from the library documentation</summary>

Function: hh264bsdCroppingParams

Functional description:
Get cropping parameters of the active SPS

Inputs:
pStorage    pointer to storage structure

Outputs:
croppingFlag    flag indicating if cropping params present is
stored here
leftOffset      cropping left offset in pixels is stored here
width           width of the image after cropping is stored here
topOffset       cropping top offset in pixels is stored here
height          height of the image after cropping is stored here

</details>

**C implementation:** [h264bsd_decoder.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-970)

Source: [h264bsd_decoder.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-947) · [h264bsd_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-78) · [LMX adapter: video.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-697)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:78 (h264bsd: h264bsdCroppingParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-78) · [LMX adapter: video.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-697)


<a id="method-capi_c1b625c2f0adf553"></a>
## `h264bsdDecode`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `byteStrm` | `@u8` | Encoded H.264 byte stream containing the NAL unit to read. † |
| `len` | `u32` | Number of encoded bytes available in the supplied stream buffer. † |
| `picId` | `u32` | Application-assigned picture identifier retained for later output. † |
| `readBytes` | `@u32` | Receives the number of input bytes consumed. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecode ( storage_t * pStorage , u8 * byteStrm , u32 len , u32 picId , u32 * readBytes )
```

**Result:** H264BSD_RDY             decoding finished, nothing special
H264BSD_PIC_RDY         decoding of a picture finished
H264BSD_HDRS_RDY        param sets activated, information like
picture dimensions etc can be read
H264BSD_ERROR           error in decoding
H264BSD_PARAM_SET_ERROR serius error in decoding, failed to
activate param sets

------------------------------------------------------------------------------

**Call shape [`h264bsdDecode`](../video.lm2#L731):**

```lm2
video\h264bsd\h264bsdDecode(input_pStorage input_byteStrm input_len input_picId input_readBytes)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecode

Functional description:
Decode a NAL unit. This function calls other modules to perform
tasks like
extract and decode NAL unit from the byte stream
decode parameter sets
decode slice header and slice data
conceal errors in the picture
perform deblocking filtering

This function contains top level control logic of the decoder.

Inputs:
pStorage        pointer to storage data structure
byteStrm        pointer to stream buffer given by application
len             length of the buffer in bytes
picId           identifier for a picture, assigned by the
application

Outputs:
readBytes       number of bytes read from the stream is stored
here

</details>

**C implementation:** [h264bsd_decoder.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-152)

Source: [h264bsd_decoder.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-115) · [h264bsd_decoder.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-65) · [LMX adapter: video.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:65 (h264bsd: h264bsdDecode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-65) · [LMX adapter: video.lm2:714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-714)


<a id="method-capi_178837f759e78f26"></a>
## `h264bsdDecodeExpGolombMapped`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@u32` | Receives the integer decoded from the selected Exp-Golomb representation. † |
| `isIntra` | `u32` | Selects the intra-macroblock rather than inter-macroblock coded-block-pattern mapping. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombMapped ( strmData_t * pStrmData , u32 * value , u32 isIntra )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombMapped`](../video.lm2#L1110):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombMapped(input_pStrmData input_value input_isIntra)
```

<details>
<summary>Details from the library documentation</summary>

5.3  Function: h264bsdDecodeExpGolombMapped

Functional description:
Decode mapped Exp-Golomb code. Code num is determined by
h264bsdDecodeExpGolombUnsigned and then mapped to codedBlockPattern
either for intra or inter macroblock. The mapping is implemented by
look-up tables defined in the beginning of the file.

Inputs:
pStrmData       pointer to stream data structure
isIntra         flag to indicate if intra or inter mapping is to
be used

Outputs:
value           decoded code word is stored here

</details>

**C implementation:** [h264bsd_vlc.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-302)

Source: [h264bsd_vlc.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-278) · [h264bsd_vlc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-57) · [LMX adapter: video.lm2:1098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1098)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a0d615548b14b32e"></a>
## `h264bsdDecodeExpGolombSigned`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@i32` | Receives the integer decoded from the selected Exp-Golomb representation. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombSigned ( strmData_t * pStrmData , i32 * value )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombSigned`](../video.lm2#L802):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombSigned(input_pStrmData input_value)
```

<details>
<summary>Details from the library documentation</summary>

5.2  Function: h264bsdDecodeExpGolombSigned

Functional description:
Decode signed Exp-Golomb code. Code num is determined by
h264bsdDecodeExpGolombUnsigned and then mapped to signed
representation as

symbol = (-1)^(codeNum+1) * (codeNum+1)/2

Signed symbols shall be in the range [-2^31, 2^31 - 1]. Symbol
-2^31 is obtained when codeNum is 2^32, which cannot be expressed
by unsigned 32-bit value. This is signaled as a special case from
the h264bsdDecodeExpGolombUnsigned by setting codeNum to
BIG_CODE_NUM and returning HANTRO_NOK status.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
value           decoded code word is stored here

</details>

**C implementation:** [h264bsd_vlc.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-232)

Source: [h264bsd_vlc.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-203) · [h264bsd_vlc.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-55) · [LMX adapter: video.lm2:792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-792)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_79617c18407b9545"></a>
## `h264bsdDecodeExpGolombTruncated`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@u32` | Receives the integer decoded from the selected Exp-Golomb representation. † |
| `greaterThanOne` | `u32` | Selects Exp-Golomb decoding when the range exceeds one, or the single-bit special case otherwise. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombTruncated ( strmData_t * pStrmData , u32 * value , u32 greaterThanOne )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombTruncated`](../video.lm2#L1094):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombTruncated(input_pStrmData input_value input_greaterThanOne)
```

<details>
<summary>Details from the library documentation</summary>

5.4  Function: h264bsdDecodeExpGolombTruncated

Functional description:
Decode truncated Exp-Golomb code. greaterThanOne flag indicates
the range of the symbol to be decoded as follows:
FALSE   ->  [0,1]
TRUE    ->  [0,2^32-1]

If flag is false the decoding is performed by reading one bit
from the stream with h264bsdGetBits and mapping this to decoded
symbol as
symbol = bit ? 0 : 1

Otherwise, i.e. when flag is TRUE, code num is determined by
h264bsdDecodeExpGolombUnsigned and this is used as the decoded
symbol.

Inputs:
pStrmData       pointer to stream data structure
greaterThanOne  flag to indicate if range is wider than [0,1]

Outputs:
value           decoded code word is stored here

</details>

**C implementation:** [h264bsd_vlc.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-365)

Source: [h264bsd_vlc.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-333) · [h264bsd_vlc.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-60) · [LMX adapter: video.lm2:1081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a886825cfffaf152"></a>
## `h264bsdDecodeExpGolombUnsigned`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@u32` | Receives the integer decoded from the selected Exp-Golomb representation. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombUnsigned ( strmData_t * pStrmData , u32 * value )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found, note exception
with BIG_CODE_NUM

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombUnsigned`](../video.lm2#L1076):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombUnsigned(input_pStrmData input_value)
```

<details>
<summary>Details from the library documentation</summary>

5.1  Function: h264bsdDecodeExpGolombUnsigned

Functional description:
Decode unsigned Exp-Golomb code. This is the same as codeNum used
in other Exp-Golomb code mappings. Code num (i.e. the decoded
symbol) is determined as

codeNum = 2^leadingZeros - 1 + GetBits(leadingZeros)

Normal decoded symbols are in the range [0, 2^32 - 2]. Symbol
2^32-1 is indicated by BIG_CODE_NUM with return value HANTRO_OK
while symbol 2^32  is indicated by BIG_CODE_NUM with return value
HANTRO_NOK.  These two symbols are special cases with code length
of 65, i.e.  32 '0' bits, a '1' bit, and either 0 or 1 represented
by 32 bits.

Symbol 2^32 is out of unsigned 32-bit range but is needed for
DecodeExpGolombSigned to express value -2^31.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
codeNum         decoded code word is stored here

</details>

**C implementation:** [h264bsd_vlc.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-105)

Source: [h264bsd_vlc.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-71) · [h264bsd_vlc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=en#line-53) · [LMX adapter: video.lm2:1066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1066)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)

<a id="scenario-more_systems_h264_golomb"></a>
**Read three numbers from an H.264 bitstream**

An exponential Golomb code represents small integers with short bit sequences. Pack the codes 1, 010 and 011 into the byte 0xA6.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_h264bsd.lm2"

MoreSystemsH264Golomb:
    return: int
    run:
        []uchar: bytes := [0xa6]
        video\h264bsd\strmData_t: stream
        stream\pStrmBuffStart := @bytes[0]
        stream\pStrmCurrPos := @bytes[0]
        stream\bitPosInWord := 0
        stream\strmBuffSize := 1
        stream\strmBuffReadBits := 0
        uint:
            value := 99
            expected := 0
        while: expected < 3
            Standard\assert(video\h264bsd\h264bsdDecodeExpGolombUnsigned(@stream @value) = H264bsdNative\HANTRO_OK())
            Standard\assert(value = expected)
            expected += 1
        Standard\assert(stream\strmBuffReadBits = 7)
        Standard\assert(video\h264bsd\h264bsdGetBits(@stream 1) = 0)
        Standard\assert(stream\strmBuffReadBits = 8)
        Standard\puts("Exp-Golomb values = 0, 1, 2; bits = 7")
        return: 0
```

The decoder reads 0, 1 and 2 in order, consuming seven bits. The final zero bit remains unread.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f127c7289ff61b3f"></a>
## `h264bsdDecodeMacroblock`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `pMbLayer` | `@macroblockLayer_t` | Parsed macroblock-layer data containing prediction modes, motion information and residual coefficients. † |
| `currImage` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `qpY` | `@i32` | In/out luma quantization parameter carried from the slice and updated for the macroblock. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |
| `constrainedIntraPredFlag` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeMacroblock ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , image_t * currImage , dpbStorage_t * dpb , i32 * qpY , u32 mbNum , u32 constrainedIntraPredFlag , u8 * data )
```

**Result:** HANTRO_OK     success
HANTRO_NOK    error in macroblock decoding

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeMacroblock`](../video.lm2#L457):**

```lm2
video\h264bsd\h264bsdDecodeMacroblock(input_pMb input_pMbLayer input_currImage input_dpb input_qpY input_mbNum input_constrainedIntraPredFlag input_data)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecodeMacroblock

Functional description:
Decode one macroblock and write into output image.

Inputs:
pMb           pointer to macroblock specific information
mbLayer       pointer to current macroblock data from stream
currImage     pointer to output image
dpb           pointer to decoded picture buffer
qpY           pointer to slice QP
mbNum         current macroblock number
constrainedIntraPred  flag specifying if neighbouring inter
macroblocks are used in intra prediction

Outputs:
pMb           structure is updated with current macroblock
currImage     decoded macroblock is written into output image

</details>

**C implementation:** [h264bsd_macroblock_layer.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-965)

Source: [h264bsd_macroblock_layer.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-938) · [h264bsd_macroblock_layer.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-200) · [LMX adapter: video.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1d8d36d391e6dd1d"></a>
## `h264bsdDecodeMacroblockLayer`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pMbLayer` | `@macroblockLayer_t` | Destination for decoded macroblock syntax, prediction data and residual coefficients. † |
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `sliceType` | `u32` | Coded slice category selecting intra/inter decoding or concealment behaviour. † |
| `numRefIdxActive` | `u32` | Number of active reference-picture indices available to the slice. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeMacroblockLayer ( strmData_t * pStrmData , macroblockLayer_t * pMbLayer , mbStorage_t * pMb , u32 sliceType , u32 numRefIdxActive )
```

**Result:** HANTRO_OK         success
HANTRO_NOK        end of stream or error in stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeMacroblockLayer`](../video.lm2#L843):**

```lm2
video\h264bsd\h264bsdDecodeMacroblockLayer(input_pStrmData input_pMbLayer input_pMb input_sliceType input_numRefIdxActive)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdDecodeMacroblockLayer

Functional description:
Parse macroblock specific information from bit stream.

Inputs:
pStrmData         pointer to stream data structure
pMb               pointer to macroblock storage structure
sliceType         type of the current slice
numRefIdxActive   maximum reference index

Outputs:
pMbLayer          stores the macroblock data parsed from stream

</details>

**C implementation:** [h264bsd_macroblock_layer.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-134)

Source: [h264bsd_macroblock_layer.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-112) · [h264bsd_macroblock_layer.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-191) · [LMX adapter: video.lm2:827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6f60c16618fc31a5"></a>
## `h264bsdDecodeNalUnit`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pNalUnit` | `@nalUnit_t` | Receives the parsed NAL header, including unit type and reference-picture priority. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeNalUnit ( strmData_t * pStrmData , nalUnit_t * pNalUnit )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid NAL unit header information

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeNalUnit`](../video.lm2#L858):**

```lm2
video\h264bsd\h264bsdDecodeNalUnit(input_pStrmData input_pNalUnit)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdDecodeNalUnit

Functional description:
Decode NAL unit header information

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pNalUnit        NAL unit header information is stored here

</details>

**C implementation:** [h264bsd_nal_unit.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=en#line-69)

Source: [h264bsd_nal_unit.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=en#line-50) · [h264bsd_nal_unit.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.h&lang=en#line-74) · [LMX adapter: video.lm2:848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-848)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f39c65f309ebcf44"></a>
## `h264bsdDecodePicOrderCnt`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `poc` | `@pocStorage_t` | In/out state retaining prior picture-order calculations for the next picture. † |
| `sps` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `sliceHeader` | `@sliceHeader_t` | Current slice header containing frame number and picture-order-count fields. † |
| `pNalUnit` | `@nalUnit_t` | Current NAL header specifying the unit type and whether the picture is a reference. † |

**LMX result type:** `i32`.

```c
i32 h264bsdDecodePicOrderCnt ( pocStorage_t * poc , seqParamSet_t * sps , sliceHeader_t * sliceHeader , nalUnit_t * pNalUnit )
```

**Result:** picture order count

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodePicOrderCnt`](../video.lm2#L578):**

```lm2
video\h264bsd\h264bsdDecodePicOrderCnt(input_poc input_sps input_sliceHeader input_pNalUnit)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecodePicOrderCnt

Functional description:
Compute picture order count for a picture. Function implements
computation of all POC types (0, 1 and 2), type is obtained from
sps. See standard for description of the POC types and how POC is
computed for each type.

Function returns the minimum of top field and bottom field pic
order counts.

Inputs:
poc         pointer to previous results
sps         pointer to sequence parameter set
slicHeader  pointer to current slice header, frame number and
other params needed for POC computation
pNalUnit    pointer to current NAL unit structrue, function needs
to know if this is an IDR picture and also if this is
a reference picture

Outputs:
poc         results stored here for computation of next POC

</details>

**C implementation:** [h264bsd_pic_order_cnt.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=en#line-80)

Source: [h264bsd_pic_order_cnt.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=en#line-50) · [h264bsd_pic_order_cnt.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.h&lang=en#line-65) · [LMX adapter: video.lm2:565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-565)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_be94eaeff1db64dd"></a>
## `h264bsdDecodePicParamSet`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodePicParamSet ( strmData_t * pStrmData , picParamSet_t * pPicParamSet )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, invalid information or end of stream
MEMORY_ALLOCATION_ERROR for memory allocation failure

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodePicParamSet`](../video.lm2#L892):**

```lm2
video\h264bsd\h264bsdDecodePicParamSet(input_pStrmData input_pPicParamSet)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdDecodePicParamSet

Functional description:
Decode picture parameter set information from the stream.

Function allocates memory for
- run lengths if slice group map type is 0
- top-left and bottom-right arrays if map type is 2
- for slice group ids if map type is 6

Validity of some of the slice group mapping information depends
on the image dimensions which are not known here. Therefore the
validity has to be checked afterwards, currently in the parameter
set activation phase.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pPicParamSet    decoded information is stored here

</details>

**C implementation:** [h264bsd_pic_param_set.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=en#line-90)

Source: [h264bsd_pic_param_set.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=en#line-59) · [h264bsd_pic_param_set.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.h&lang=en#line-74) · [LMX adapter: video.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-882)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_020e9d6074e0b5d6"></a>
## `h264bsdDecodeResidualBlockCavlc`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `coeffLevel` | `@i32` | Destination for the decoded nonzero transform-coefficient levels. † |
| `nc` | `i32` | Neighbour-derived nonzero-coefficient context selecting the CAVLC coefficient-token table. † |
| `maxNumCoeff` | `u32` | Maximum number of coefficients in the residual block being decoded. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeResidualBlockCavlc ( strmData_t * pStrmData , i32 * coeffLevel , i32 nc , u32 maxNumCoeff )
```

**Result:** numCoeffs             on bits [4,11] if successful
coeffMap              on bits [16,31] if successful, this is bit map
where each bit indicates if the corresponding
coefficient was zero (0) or non-zero (1)
HANTRO_NOK            end of stream or error in stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeResidualBlockCavlc`](../video.lm2#L822):**

```lm2
video\h264bsd\h264bsdDecodeResidualBlockCavlc(input_pStrmData input_coeffLevel input_nc input_maxNumCoeff)
```

<details>
<summary>Details from the library documentation</summary>

Function: DecodeResidualBlockCavlc

Functional description:
Function to decode one CAVLC coded block. This corresponds to
syntax elements residual_block_cavlc() in the standard.

Inputs:
pStrmData             pointer to stream data structure
nc                    nC value
maxNumCoeff           maximum number of residual coefficients

Outputs:
coeffLevel            stores decoded coefficient levels

</details>

**C implementation:** [h264bsd_cavlc.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=en#line-749)

Source: [h264bsd_cavlc.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=en#line-724) · [h264bsd_cavlc.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.h&lang=en#line-52) · [LMX adapter: video.lm2:807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-807)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_797ef26fa893361f"></a>
## `h264bsdDecodeSeiMessage`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `pSeiMessage` | `@seiMessage_t` | Destination structure for supplemental enhancement information decoded from the NAL payload. † |
| `numSliceGroups` | `u32` | Number of picture slice groups used to interpret supplemental slice-group information. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeSeiMessage ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , seiMessage_t * pSeiMessage , u32 numSliceGroups )
```

**Native result:** `u32`.

**Call shape [`h264bsdDecodeSeiMessage`](../video.lm2#L1006):**

```lm2
video\h264bsd\h264bsdDecodeSeiMessage(input_pStrmData input_pSeqParamSet input_pSeiMessage input_numSliceGroups)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecodeSeiMessage

Functional description:
<++>
Inputs:
<++>
Outputs:
<++>

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_sei.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=en#line-179)

Source: [h264bsd_sei.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=en#line-166) · [h264bsd_sei.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.h&lang=en#line-246) · [LMX adapter: video.lm2:993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-993)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e90b532a937a7790"></a>
## `h264bsdDecodeSeqParamSet`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeSeqParamSet ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, invalid information or end of stream
MEMORY_ALLOCATION_ERROR for memory allocation failure

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSeqParamSet`](../video.lm2#L907):**

```lm2
video\h264bsd\h264bsdDecodeSeqParamSet(input_pStrmData input_pSeqParamSet)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdDecodeSeqParamSet

Functional description:
Decode sequence parameter set information from the stream.

Function allocates memory for offsetForRefFrame array if
picture order count type is 1 and numRefFramesInPicOrderCntCycle
is greater than zero.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pSeqParamSet    decoded information is stored here

</details>

**C implementation:** [h264bsd_seq_param_set.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-84)

Source: [h264bsd_seq_param_set.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-60) · [h264bsd_seq_param_set.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=en#line-81) · [LMX adapter: video.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-897)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9ba2b212d6e708d9"></a>
## `h264bsdDecodeSliceData`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `currImage` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `pSliceHeader` | `@sliceHeader_t` | Parsed current slice header determining slice type, macroblock range and decoding parameters. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeSliceData ( strmData_t * pStrmData , storage_t * pStorage , image_t * currImage , sliceHeader_t * pSliceHeader )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceData`](../video.lm2#L1047):**

```lm2
video\h264bsd\h264bsdDecodeSliceData(input_pStrmData input_pStorage input_currImage input_pSliceHeader)
```

<details>
<summary>Details from the library documentation</summary>

5.1  Function name: h264bsdDecodeSliceData

Functional description:
Decode one slice. Function decodes stream data, i.e. macroblocks
and possible skip_run fields. h264bsdDecodeMacroblock function is
called to handle all other macroblock related processing.
Macroblock to slice group mapping is considered when next
macroblock to process is determined (h264bsdNextMbAddress function)
map

Inputs:
pStrmData       pointer to stream data structure
pStorage        pointer to storage structure
currImage       pointer to current processed picture, needed for
intra prediction of the macroblocks
pSliceHeader    pointer to slice header of the current slice

Outputs:
currImage       processed macroblocks are written to current image
pStorage        mbStorage structure of each processed macroblock
is updated here

</details>

**C implementation:** [h264bsd_slice_data.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-86)

Source: [h264bsd_slice_data.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-56) · [h264bsd_slice_data.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=en#line-54) · [LMX adapter: video.lm2:1032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_b543ee9a4291dc61"></a>
## `h264bsdDecodeSliceGroupMap`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `map` | `@u32` | Destination array assigning each picture macroblock to a slice group. † |
| `pps` | `@picParamSet_t` | H.264 picture parameter set. † |
| `sliceGroupChangeCycle` | `u32` | Slice-group change-cycle value controlling the current dynamic slice-group map. † |
| `picWidth` | `u32` | Picture width measured in macroblocks. † |
| `picHeight` | `u32` | Picture height measured in macroblocks. † |

```c
void h264bsdDecodeSliceGroupMap ( u32 * map , picParamSet_t * pps , u32 sliceGroupChangeCycle , u32 picWidth , u32 picHeight )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceGroupMap`](../video.lm2#L1223):**

```lm2
video\h264bsd\h264bsdDecodeSliceGroupMap(input_map input_pps input_sliceGroupChangeCycle input_picWidth input_picHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecodeSliceGroupMap

Functional description:
Function to decode macroblock to slice group map. Construction
of different slice group map types is handled by separate
functions defined above. See standard for details how slice group
maps are computed.

Inputs:
pps                     active picture parameter set
sliceGroupChangeCycle   slice_group_change_cycle
picWidth                picture width in macroblocks
picHeight               picture height in macroblocks

Outputs:
map                     slice group map is stored here

</details>

**C implementation:** [h264bsd_slice_group_map.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=en#line-504)

Source: [h264bsd_slice_group_map.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=en#line-480) · [h264bsd_slice_group_map.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.h&lang=en#line-53) · [LMX adapter: video.lm2:1211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1211)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c50b0b5fcf92f1b4"></a>
## `h264bsdDecodeSliceHeader`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSliceHeader` | `@sliceHeader_t` | Destination for parsed slice-header fields and reference-picture instructions. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |
| `pNalUnit` | `@nalUnit_t` | Current NAL header specifying the unit type and whether the picture is a reference. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeSliceHeader ( strmData_t * pStrmData , sliceHeader_t * pSliceHeader , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnit_t * pNalUnit )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data or end of stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceHeader`](../video.lm2#L1027):**

```lm2
video\h264bsd\h264bsdDecodeSliceHeader(input_pStrmData input_pSliceHeader input_pSeqParamSet input_pPicParamSet input_pNalUnit)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdDecodeSliceHeader

Functional description:
Decode slice header data from the stream.

Inputs:
pStrmData       pointer to stream data structure
pSeqParamSet    pointer to active sequence parameter set
pPicParamSet    pointer to active picture parameter set
pNalUnit        pointer to current NAL unit structure

Outputs:
pSliceHeader    decoded data is stored here

</details>

**C implementation:** [h264bsd_slice_header.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-96)

Source: [h264bsd_slice_header.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-74) · [h264bsd_slice_header.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=en#line-135) · [LMX adapter: video.lm2:1011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1011)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1617ef3ec9108f8f"></a>
## `h264bsdDecodeVuiParameters`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pVuiParameters` | `@vuiParameters_t` | Destination for video usability information, including aspect ratio, colour, timing and buffering fields. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeVuiParameters ( strmData_t * pStrmData , vuiParameters_t * pVuiParameters )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data or end of stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeVuiParameters`](../video.lm2#L1126):**

```lm2
video\h264bsd\h264bsdDecodeVuiParameters(input_pStrmData input_pVuiParameters)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDecodeVuiParameters

Functional description:
Decode VUI parameters from the stream. See standard for details.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pVuiParameters  decoded information is stored here

</details>

**C implementation:** [h264bsd_vui.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=en#line-82)

Source: [h264bsd_vui.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=en#line-63) · [h264bsd_vui.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.h&lang=en#line-127) · [LMX adapter: video.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_56edf3d82b3b6999"></a>
## `h264bsdDpbOutputPicture`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

**LMX result type:** `@dpbOutPicture_t`.

```c
dpbOutPicture_t * h264bsdDpbOutputPicture ( dpbStorage_t * dpb )
```

**Result:** pointer to output picture structure, NULL if no pictures to
display

------------------------------------------------------------------------------

**Call shape [`h264bsdDpbOutputPicture`](../video.lm2#L1643):**

```lm2
video\h264bsd\h264bsdDpbOutputPicture(input_dpb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdDpbOutputPicture

Functional description:
Function to get next display order picture from the output buffer.

</details>

**C implementation:** [h264bsd_dpb.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1473)

Source: [h264bsd_dpb.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1460) · [h264bsd_dpb.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-143) · [LMX adapter: video.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1635)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:143 (h264bsd: h264bsdDpbOutputPicture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-143) · [LMX adapter: video.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1635)


<a id="method-capi_425f413b59555bf9"></a>
## `h264bsdExtractNalUnit`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pByteStream` | `@u8` | Encoded H.264 byte stream containing the NAL unit to read. † |
| `len` | `u32` | Number of encoded bytes available in the supplied stream buffer. † |
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `readBytes` | `@u32` | Receives the number of input bytes consumed. † |

**LMX result type:** `u32`.

```c
u32 h264bsdExtractNalUnit ( u8 * pByteStream , u32 len , strmData_t * pStrmData , u32 * readBytes )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      error in byte stream

------------------------------------------------------------------------------

**Call shape [`h264bsdExtractNalUnit`](../video.lm2#L1498):**

```lm2
video\h264bsd\h264bsdExtractNalUnit(input_pByteStream input_len input_pStrmData input_readBytes)
```

<details>
<summary>Details from the library documentation</summary>

Function name: ExtractNalUnit

Functional description:
Extracts one NAL unit from the byte stream buffer. Removes
emulation prevention bytes if present. The original stream buffer
is used directly and is therefore modified if emulation prevention
bytes are present in the stream.

Stream buffer is assumed to contain either exactly one NAL unit
and nothing else, or one or more NAL units embedded in byte
stream format described in the Annex B of the standard. Function
detects which one is used based on the first bytes in the buffer.

Inputs:
pByteStream     pointer to byte stream buffer
len             length of the stream buffer (in bytes)

Outputs:
pStrmData       stream information is stored here
readBytes       number of bytes "consumed" from the stream buffer

</details>

**C implementation:** [h264bsd_byte_stream.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=en#line-81)

Source: [h264bsd_byte_stream.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=en#line-52) · [h264bsd_byte_stream.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.h&lang=en#line-51) · [LMX adapter: video.lm2:1484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7a04e6c7054e3e58"></a>
## `h264bsdFillBlock`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `fill` | `@u8` | Destination for the reference block, extended by edge pixels where necessary. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `blockWidth` | `u32` | Width in pixels of the output reference block. † |
| `blockHeight` | `u32` | Height in pixels of the output reference block. † |
| `fillScanLength` | `u32` | Destination row length in pixels, including the distance to the next row. † |

```c
void h264bsdFillBlock ( u8 * ref , u8 * fill , i32 x0 , i32 y0 , u32 width , u32 height , u32 blockWidth , u32 blockHeight , u32 fillScanLength )
```

**Native result:** `void`.

**Call shape [`h264bsdFillBlock`](../video.lm2#L1378):**

```lm2
video\h264bsd\h264bsdFillBlock(input_ref input_fill input_x0 input_y0 input_width input_height input_blockWidth input_blockHeight input_fillScanLength)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFillBlock

Functional description:
This function gets a block of reference pels. It determines whether
overfilling is needed or not and repeatedly calls an appropriate
function (by using a function pointer) that fills one row the block.
Inputs:
ref               pointer to reference frame
x0                x-coordinate for block
y0                y-coordinate for block
width             width of reference frame
height            height of reference frame
blockWidth        width of block
blockHeight       height of block
fillScanLength    length of a line in output array (pixels)
Outputs:
fill              pointer to array where output block is written

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2244)

Source: [h264bsd_reconstruct.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2222) · [h264bsd_reconstruct.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-72) · [LMX adapter: video.lm2:1363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1363)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:72 (h264bsd: h264bsdFillBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-72) · [LMX adapter: video.lm2:1363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1363)


<a id="method-capi_69a14b56f2011420"></a>
## `h264bsdFillRow7`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `fill` | `@u8` | Destination row receiving copied samples and replicated edge pixels. † |
| `left` | `i32` | Number of pixels to fill by repeating the left edge sample. † |
| `center` | `i32` | Number of central pixels to copy from the reference row. † |
| `right` | `i32` | Number of pixels to fill by repeating the right edge sample. † |

```c
void h264bsdFillRow7 ( u8 * ref , u8 * fill , i32 left , i32 center , i32 right )
```

**Native result:** `void`.

**Call shape [`h264bsdFillRow7`](../video.lm2#L1275):**

```lm2
video\h264bsd\h264bsdFillRow7(input_ref input_fill input_left input_center input_right)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFillRow7

Functional description:
This function gets a row of reference pels when horizontal coordinate
is partly negative or partly greater than reference picture width
(overfilling some pels on left and/or right edge).
Inputs:
ref       pointer to reference samples
left      amount of pixels to overfill on left-edge
center    amount of pixels to copy
right     amount of pixels to overfill on right-edge
Outputs:
fill      pointer where samples are stored

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2192)

Source: [h264bsd_reconstruct.c:2174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2174) · [h264bsd_reconstruct.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-203) · [LMX adapter: video.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:203 (h264bsd: h264bsdFillRow7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-203) · [LMX adapter: video.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1265)


<a id="method-capi_dc57902dcaabb57f"></a>
## `h264bsdFilterPicture`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mb` | `@mbStorage_t` | H.264 macroblock state. † |

```c
void h264bsdFilterPicture ( image_t * image , mbStorage_t * mb )
```

**Native result:** `void`.

**Call shape [`h264bsdFilterPicture`](../video.lm2#L320):**

```lm2
video\h264bsd\h264bsdFilterPicture(input_image input_mb)
```

**C implementation — source variants:** [h264bsd_deblocking.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-575) · [h264bsd_deblocking.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-1775)

Source: [h264bsd_deblocking.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.h&lang=en#line-52) · [LMX adapter: video.lm2:314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8868a3288054e45a"></a>
## `h264bsdFlushBits`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `numBits` | `u32` | Number of bits to consume from the encoded stream. † |

**LMX result type:** `u32`.

```c
u32 h264bsdFlushBits ( strmData_t * pStrmData , u32 numBits )
```

**Result:** HANTRO_OK       success
END_OF_STREAM   not enough bits left

------------------------------------------------------------------------------

**Call shape [`h264bsdFlushBits`](../video.lm2#L1141):**

```lm2
video\h264bsd\h264bsdFlushBits(input_pStrmData input_numBits)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFlushBits

Functional description:
Remove bits from the stream buffer

Input:
pStrmData       pointer to stream data structure
numBits         number of bits to remove

Output:
none

</details>

**C implementation:** [h264bsd_stream.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-189)

Source: [h264bsd_stream.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-169) · [h264bsd_stream.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-63) · [LMX adapter: video.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1131)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3f1b68bc2b3b62eb"></a>
## `h264bsdFlushBuffer`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdFlushBuffer ( storage_t * pStorage )
```

**Native result:** `void`.

**Call shape [`h264bsdFlushBuffer`](../video.lm2#L1783):**

```lm2
video\h264bsd\h264bsdFlushBuffer(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFlushBuffer

Functional description:
Flush the decoded picture buffer, see dpb.c for details

Inputs:
pStorage    pointer to storage data structure

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_decoder.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-834)

Source: [h264bsd_decoder.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-822) · [h264bsd_decoder.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-84) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:84 (h264bsd: h264bsdFlushBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-84) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)


<a id="method-capi_acc63da2101fb572"></a>
## `h264bsdFlushDpb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdFlushDpb ( dpbStorage_t * dpb )
```

**Native result:** `void`.

**Call shape [`h264bsdFlushDpb`](../video.lm2#L1664):**

```lm2
video\h264bsd\h264bsdFlushDpb(input_dpb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFlushDpb

Functional description:
Function to flush the DPB. Function puts all pictures needed for
display into the output buffer. This function shall be called in
the end of the stream to obtain pictures buffered for display
re-ordering purposes.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_dpb.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1501)

Source: [h264bsd_dpb.c:1489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1489) · [h264bsd_dpb.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-145) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:145 (h264bsd: h264bsdFlushDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-145) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)


<a id="method-capi_c7c21b60f0282daa"></a>
## `h264bsdFree`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdFree ( storage_t * pStorage )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdFree`](../video.lm2#L1790):**

```lm2
video\h264bsd\h264bsdFree(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdFree

Functional description:
Free storage for a decoder

Inputs:
pStorage            pointer to storage structure

Outputs:
none

</details>

**C implementation:** [h264bsd_decoder.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1133)

Source: [h264bsd_decoder.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1115) · [h264bsd_decoder.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-89) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:89 (h264bsd: h264bsdFree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-89) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)


<a id="method-capi_6c972a1f804afe88"></a>
## `h264bsdFreeDpb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdFreeDpb ( dpbStorage_t * dpb )
```

**Native result:** `void`.

**Call shape [`h264bsdFreeDpb`](../video.lm2#L1670):**

```lm2
video\h264bsd\h264bsdFreeDpb(input_dpb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdFreeDpb

Functional description:
Function to free memories reserved for the DPB.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_dpb.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1524)

Source: [h264bsd_dpb.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1515) · [h264bsd_dpb.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-147) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:147 (h264bsd: h264bsdFreeDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-147) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)


<a id="method-capi_d9def4e63af4b46b"></a>
## `h264bsdGetBits`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `numBits` | `u32` | Number of bits to consume from the encoded stream. † |

**LMX result type:** `u32`.

```c
u32 h264bsdGetBits ( strmData_t * pStrmData , u32 numBits )
```

**Result:** bits read from stream
END_OF_STREAM if not enough bits left

------------------------------------------------------------------------------

**Call shape [`h264bsdGetBits`](../video.lm2#L1150):**

```lm2
video\h264bsd\h264bsdGetBits(input_pStrmData input_numBits)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdGetBits

Functional description:
Read and remove bits from the stream buffer.

Input:
pStrmData   pointer to stream data structure
numBits     number of bits to read

Output:
none

</details>

**C implementation:** [h264bsd_stream.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-73)

Source: [h264bsd_stream.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-53) · [h264bsd_stream.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-59) · [LMX adapter: video.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1131)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fdbe85514e459fad"></a>
## `h264bsdGetNeighbourMb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `neighbour` | `neighbourMb_e` | Relative neighbour position selecting the macroblock to inspect. † |

**LMX result type:** `@mbStorage_t`.

```c
mbStorage_t * h264bsdGetNeighbourMb ( mbStorage_t * pMb , neighbourMb_e neighbour )
```

**Result:** pointer to neighbour macroblock
NULL if not available

------------------------------------------------------------------------------

**Call shape [`h264bsdGetNeighbourMb`](../video.lm2#L405):**

```lm2
video\h264bsd\h264bsdGetNeighbourMb(input_pMb input_neighbour)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdGetNeighbourMb

Functional description:
Get pointer to neighbour macroblock.

Inputs:
pMb         pointer to macroblock structure of the macroblock
whose neighbour is wanted
neighbour   indicates which neighbour is wanted

Outputs:
none

</details>

**C implementation:** [h264bsd_neighbour.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-199)

Source: [h264bsd_neighbour.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-178) · [h264bsd_neighbour.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-69) · [LMX adapter: video.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_687c36def289e346"></a>
## `h264bsdGetNeighbourPels`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `above` | `@u8` | Destination for samples from macroblocks above the current macroblock. † |
| `left` | `@u8` | Destination for samples from macroblocks to the left of the current macroblock. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |

```c
void h264bsdGetNeighbourPels ( image_t * image , u8 * above , u8 * left , u32 mbNum )
```

**Native result:** `void`.

**Call shape [`h264bsdGetNeighbourPels`](../video.lm2#L348):**

```lm2
video\h264bsd\h264bsdGetNeighbourPels(input_image input_above input_left input_mbNum)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdGetNeighbourPels

Functional description:
Get pixel values from neighbouring macroblocks into 'above'
and 'left' arrays.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_intra_prediction.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-545)

Source: [h264bsd_intra_prediction.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-535) · [h264bsd_intra_prediction.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-64) · [LMX adapter: video.lm2:338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_dfcb44ba833de815"></a>
## `h264bsdGetRefPicData`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `index` | `u32` | Index selecting a reference picture from the decoded-picture buffer. † |

**LMX result type:** `@u8`.

```c
u8 * h264bsdGetRefPicData ( dpbStorage_t * dpb , u32 index )
```

**Result:** pointer to desired reference picture data
NULL if invalid index or non-existing picture referred

------------------------------------------------------------------------------

**Call shape [`h264bsdGetRefPicData`](../video.lm2#L223):**

```lm2
video\h264bsd\h264bsdGetRefPicData(input_dpb input_index)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdGetRefPicData

Functional description:
Function to get reference picture data from the reference picture
list

</details>

**C implementation:** [h264bsd_dpb.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-847)

Source: [h264bsd_dpb.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-833) · [h264bsd_dpb.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-122) · [LMX adapter: video.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-213)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:122 (h264bsd: h264bsdGetRefPicData)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-122) · [LMX adapter: video.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-213)


<a id="method-capi_e999410b22010c2b"></a>
## `h264bsdInit`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `noOutputReordering` | `u32` | Nonzero disables display-order reordering of decoded pictures. † |

**LMX result type:** `u32`.

```c
u32 h264bsdInit ( storage_t * pStorage , u32 noOutputReordering )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInit`](../video.lm2#L757):**

```lm2
video\h264bsd\h264bsdInit(input_pStorage input_noOutputReordering)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdInit

Functional description:
Initialize the decoder.

Inputs:
noOutputReordering  flag to indicate the decoder that it does not
have to perform reordering of display images.

Outputs:
pStorage            pointer to initialized storage structure

</details>

**C implementation:** [h264bsd_decoder.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-90)

Source: [h264bsd_decoder.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-71) · [h264bsd_decoder.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-64) · [LMX adapter: video.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-748)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:64 (h264bsd: h264bsdInit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-64) · [LMX adapter: video.lm2:748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-748)


<a id="method-capi_ad7b814ea506c5d5"></a>
## `h264bsdInitDpb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `picSizeInMbs` | `u32` | Total number of macroblocks in one picture. † |
| `dpbSize` | `u32` | Length or extent of the data referenced by `dpb`. † |
| `numRefFrames` | `u32` | Maximum number of reference pictures retained by the decoded-picture buffer. † |
| `maxFrameNum` | `u32` | Frame-number modulus defining the coded frame-number range and wraparound. † |
| `noReordering` | `u32` | Nonzero disables display-order reordering of decoded pictures. † |

**LMX result type:** `u32`.

```c
u32 h264bsdInitDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

**Result:** HANTRO_OK       success
MEMORY_ALLOCATION_ERROR if memory allocation failed

------------------------------------------------------------------------------

**Call shape [`h264bsdInitDpb`](../video.lm2#L260):**

```lm2
video\h264bsd\h264bsdInitDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInitDpb

Functional description:
Function to initialize DPB. Reserves memories for the buffer,
reference picture list and output buffer. dpbSize indicates
the maximum DPB size indicated by the levelIdc in the stream.
If noReordering flag is FALSE the DPB stores dpbSize pictures
for display reordering purposes. On the other hand, if the
flag is TRUE the DPB only stores maxRefFrames reference pictures
and outputs all the pictures immediately.

Inputs:
picSizeInMbs    picture size in macroblocks
dpbSize         size of the DPB (number of pictures)
maxRefFrames    max number of reference frames
maxFrameNum     max frame number
noReordering    flag to indicate that DPB does not have to
prepare to reorder frames for display

Outputs:
dpb             pointer to dpb data storage

</details>

**C implementation:** [h264bsd_dpb.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-981)

Source: [h264bsd_dpb.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-951) · [h264bsd_dpb.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-102) · [LMX adapter: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:102 (h264bsd: h264bsdInitDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-102) · [LMX adapter: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-246)


<a id="method-capi_22238c7504f53c6d"></a>
## `h264bsdInitMbNeighbours`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMbStorage` | `@mbStorage_t` | H.264 macroblock state. † |
| `picWidth` | `u32` | Picture width measured in macroblocks. † |
| `picSizeInMbs` | `u32` | Total number of macroblocks in one picture. † |

```c
void h264bsdInitMbNeighbours ( mbStorage_t * pMbStorage , u32 picWidth , u32 picSizeInMbs )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitMbNeighbours`](../video.lm2#L560):**

```lm2
video\h264bsd\h264bsdInitMbNeighbours(input_pMbStorage input_picWidth input_picSizeInMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInitMbNeighbours

Functional description:
Initialize macroblock neighbours. Function sets neighbour
macroblock pointers in macroblock structures to point to
macroblocks on the left, above, above-right and above-left.
Pointers are set NULL if the neighbour does not fit into the
picture.

Inputs:
picWidth        width of the picture in macroblocks
picSizeInMbs    no need to clarify

Outputs:
pMbStorage      neighbour pointers of each mbStorage structure
stored here

</details>

**C implementation:** [h264bsd_neighbour.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-128)

Source: [h264bsd_neighbour.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-104) · [h264bsd_neighbour.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-66) · [LMX adapter: video.lm2:551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-551)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72a3187b4728ae36"></a>
## `h264bsdInitRefPicList`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdInitRefPicList ( dpbStorage_t * dpb )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitRefPicList`](../video.lm2#L1677):**

```lm2
video\h264bsd\h264bsdInitRefPicList(input_dpb)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInitRefPicList

Functional description:
Function to initialize reference picture list. Function just
sets pointers in the list according to pictures in the buffer.
The buffer is assumed to contain pictures sorted according to
what the H.264 standard says about initial reference picture list.

Inputs:
dpb     pointer to dpb data structure

Outputs:
dpb     'list' field initialized

</details>

**C implementation:** [h264bsd_dpb.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1105)

Source: [h264bsd_dpb.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1084) · [h264bsd_dpb.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-118) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:118 (h264bsd: h264bsdInitRefPicList)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-118) · [LMX adapter: video.lm2:1659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1659)


<a id="method-capi_43ea02b036cd194e"></a>
## `h264bsdInitStorage`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdInitStorage ( storage_t * pStorage )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitStorage`](../video.lm2#L1797):**

```lm2
video\h264bsd\h264bsdInitStorage(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function name: h264bsdInitStorage

Functional description:
Initialize storage structure. Sets contents of the storage to '0'
except for the active parameter set ids, which are initialized
to invalid values.

Inputs:

Outputs:
pStorage    initialized data stored here

</details>

**C implementation:** [h264bsd_storage.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-87)

Source: [h264bsd_storage.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-68) · [h264bsd_storage.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-158) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_28e37bd1f0987b97"></a>
## `h264bsdInterPrediction`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `pMbLayer` | `@macroblockLayer_t` | Parsed macroblock-layer data containing prediction modes, motion information and residual coefficients. † |
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |

**LMX result type:** `u32`.

```c
u32 h264bsdInterPrediction ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , dpbStorage_t * dpb , u32 mbNum , image_t * image , u8 * data )
```

**Result:** HANTRO_OK     success
HANTRO_NOK    error in motion vector prediction

------------------------------------------------------------------------------

**Call shape [`h264bsdInterPrediction`](../video.lm2#L429):**

```lm2
video\h264bsd\h264bsdInterPrediction(input_pMb input_pMbLayer input_dpb input_mbNum input_image input_data)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterPrediction

Functional description:
Processes one inter macroblock. Performs motion vector prediction
and reconstructs prediction macroblock. Writes the final macroblock
(prediction + residual) into the output image (currImage)

Inputs:
pMb           pointer to macroblock specific information
pMbLayer      pointer to current macroblock data from stream
dpb           pointer to decoded picture buffer
mbNum         current macroblock number
currImage     pointer to output image
data          pointer where predicted macroblock will be stored

Outputs:
pMb           structure is updated with current macroblock
currImage     current macroblock is written into image
data          prediction is stored here

</details>

**C implementation — source variants:** [h264bsd_inter_prediction.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-198) · [h264bsd_inter_prediction.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-361)

Source: [h264bsd_inter_prediction.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-171) · [h264bsd_inter_prediction.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.h&lang=en#line-53) · [LMX adapter: video.lm2:410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-410)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_292820b9aef5ab22"></a>
## `h264bsdInterpolateChromaHor`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pRef` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `predPartChroma` | `@u8` | Destination for interpolated chroma samples of the predicted partition. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `xFrac` | `u32` | Horizontal fractional motion offset in eighths of a chroma sample. † |
| `chromaPartWidth` | `u32` | Width in samples of the predicted partition. † |
| `chromaPartHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateChromaHor ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaHor`](../video.lm2#L1340):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHor(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateChromaHor

Functional description:
This function performs chroma interpolation in horizontal direction. Overfilling is done only if needed.

Reference image (pRef) is
read at correct position and the predicted part is written to
macroblock's chrominance (predPartChroma)
Inputs:
pRef              pointer to reference frame Cb top-left corner
x0                integer x-coordinate for prediction
y0                integer y-coordinate for prediction
width             width of the reference frame chrominance in pixels
height            height of the reference frame chrominance in pixels
xFrac             horizontal fraction for prediction in 1/8 pixels
chromaPartWidth   width of the predicted part in pixels
chromaPartHeight  height of the predicted part in pixels
Outputs:
predPartChroma    pointer where predicted part is written

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-109)

Source: [h264bsd_reconstruct.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-86) · [h264bsd_reconstruct.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-83) · [LMX adapter: video.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:83 (h264bsd: h264bsdInterpolateChromaHor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-83) · [LMX adapter: video.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1325)


<a id="method-capi_8a07b90eb85010f2"></a>
## `h264bsdInterpolateChromaHorVer`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `predPartChroma` | `@u8` | Destination for interpolated chroma samples of the predicted partition. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `xFrac` | `u32` | Horizontal fractional motion offset in eighths of a chroma sample. † |
| `yFrac` | `u32` | Vertical fractional motion offset in eighths of a chroma sample. † |
| `chromaPartWidth` | `u32` | Width in samples of the predicted partition. † |
| `chromaPartHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateChromaHorVer ( u8 * ref , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaHorVer`](../video.lm2#L1479):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHorVer(input_ref input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateChromaHorVer

Functional description:
This function performs chroma interpolation in horizontal and
vertical direction. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock's chrominance (predPartChroma)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-301)

Source: [h264bsd_reconstruct.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-289) · [h264bsd_reconstruct.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-105) · [LMX adapter: video.lm2:1463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:105 (h264bsd: h264bsdInterpolateChromaHorVer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-105) · [LMX adapter: video.lm2:1463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1463)


<a id="method-capi_abc96977cdd27008"></a>
## `h264bsdInterpolateChromaVer`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pRef` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `predPartChroma` | `@u8` | Destination for interpolated chroma samples of the predicted partition. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `yFrac` | `u32` | Vertical fractional motion offset in eighths of a chroma sample. † |
| `chromaPartWidth` | `u32` | Width in samples of the predicted partition. † |
| `chromaPartHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateChromaVer ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaVer`](../video.lm2#L1359):**

```lm2
video\h264bsd\h264bsdInterpolateChromaVer(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateChromaVer

Functional description:
This function performs chroma interpolation in vertical direction.
Overfilling is done only if needed. Reference image (pRef) is
read at correct position and the predicted part is written to
macroblock's chrominance (predPartChroma)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-205)

Source: [h264bsd_reconstruct.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-193) · [h264bsd_reconstruct.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-94) · [LMX adapter: video.lm2:1344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:94 (h264bsd: h264bsdInterpolateChromaVer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-94) · [LMX adapter: video.lm2:1344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1344)


<a id="method-capi_329ffed4f5c73b8b"></a>
## `h264bsdInterpolateHorHalf`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateHorHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateHorHalf`](../video.lm2#L1294):**

```lm2
video\h264bsd\h264bsdInterpolateHorHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateHorHalf

Functional description:
Function to perform horizontal interpolation of pixel position 'b'
for a block. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock array (mb)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-742)

Source: [h264bsd_reconstruct.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-730) · [h264bsd_reconstruct.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-138) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:138 (h264bsd: h264bsdInterpolateHorHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-138) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)


<a id="method-capi_df782ee064db3416"></a>
## `h264bsdInterpolateHorQuarter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |
| `horOffset` | `u32` | Selects the horizontal quarter-sample position on either side of the half-sample estimate. † |

```c
void h264bsdInterpolateHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateHorQuarter`](../video.lm2#L1396):**

```lm2
video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

**C implementation:** [h264bsd_reconstruct.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-865)

Source: [h264bsd_reconstruct.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-148) · [LMX adapter: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1382)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:148 (h264bsd: h264bsdInterpolateHorQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-148) · [LMX adapter: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1382)


<a id="method-capi_c8d1cabd6db659b9"></a>
## `h264bsdInterpolateHorVerQuarter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |
| `horVerOffset` | `u32` | Two-bit selector for the horizontal and vertical quarter-sample position. † |

```c
void h264bsdInterpolateHorVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horVerOffset )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateHorVerQuarter`](../video.lm2#L1427):**

```lm2
video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
```

**C implementation:** [h264bsd_reconstruct.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1003)

Source: [h264bsd_reconstruct.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-159) · [LMX adapter: video.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1413)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:159 (h264bsd: h264bsdInterpolateHorVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-159) · [LMX adapter: video.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1413)


<a id="method-capi_20e234fad4438fd9"></a>
## `h264bsdInterpolateMidHalf`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateMidHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateMidHalf`](../video.lm2#L1307):**

```lm2
video\h264bsd\h264bsdInterpolateMidHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateMidHalf

Functional description:
Function to perform horizontal and vertical interpolation of pixel
position 'j' for a block. Overfilling is done only if needed.
Reference image (ref) is read at correct position and the predicted
part is written to macroblock array (mb)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1209)

Source: [h264bsd_reconstruct.c:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1197) · [h264bsd_reconstruct.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-170) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:170 (h264bsd: h264bsdInterpolateMidHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-170) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)


<a id="method-capi_cfa505135aa089d3"></a>
## `h264bsdInterpolateMidHorQuarter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |
| `horOffset` | `u32` | Selects the horizontal quarter-sample position on either side of the half-sample estimate. † |

```c
void h264bsdInterpolateMidHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateMidHorQuarter`](../video.lm2#L1409):**

```lm2
video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

**C implementation:** [h264bsd_reconstruct.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1599)

Source: [h264bsd_reconstruct.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-191) · [LMX adapter: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1382)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:191 (h264bsd: h264bsdInterpolateMidHorQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-191) · [LMX adapter: video.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1382)


<a id="method-capi_17d2cec8eb918880"></a>
## `h264bsdInterpolateMidVerQuarter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |
| `verOffset` | `u32` | Selects the vertical quarter-sample position on either side of the half-sample estimate. † |

```c
void h264bsdInterpolateMidVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateMidVerQuarter`](../video.lm2#L1445):**

```lm2
video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

**C implementation:** [h264bsd_reconstruct.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1395)

Source: [h264bsd_reconstruct.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-180) · [LMX adapter: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:180 (h264bsd: h264bsdInterpolateMidVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-180) · [LMX adapter: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)


<a id="method-capi_b712f13b26b16e2b"></a>
## `h264bsdInterpolateVerHalf`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdInterpolateVerHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateVerHalf`](../video.lm2#L1320):**

```lm2
video\h264bsd\h264bsdInterpolateVerHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdInterpolateVerHalf

Functional description:
Function to perform vertical interpolation of pixel position 'h'
for a block. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock array (mb)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-490)

Source: [h264bsd_reconstruct.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-478) · [h264bsd_reconstruct.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-117) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:117 (h264bsd: h264bsdInterpolateVerHalf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-117) · [LMX adapter: video.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1280)


<a id="method-capi_ef7fc9fd00a72f6b"></a>
## `h264bsdInterpolateVerQuarter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ref` | `@u8` | Reference-picture samples from which prediction or edge-extended pixels are read. † |
| `mb` | `@u8` | Destination macroblock buffer for interpolated luma prediction samples. † |
| `x0` | `i32` | Integer horizontal coordinate of the requested prediction or reference block. † |
| `y0` | `i32` | Integer vertical coordinate of the requested prediction or reference block. † |
| `width` | `u32` | Width of the reference sample plane in pixels. † |
| `height` | `u32` | Height of the reference sample plane in pixels. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |
| `verOffset` | `u32` | Selects the vertical quarter-sample position on either side of the half-sample estimate. † |

```c
void h264bsdInterpolateVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )
```

**Native result:** `void`.

**Call shape [`h264bsdInterpolateVerQuarter`](../video.lm2#L1458):**

```lm2
video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

**C implementation:** [h264bsd_reconstruct.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-608)

Source: [h264bsd_reconstruct.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-127) · [LMX adapter: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:127 (h264bsd: h264bsdInterpolateVerQuarter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-127) · [LMX adapter: video.lm2:1431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1431)


<a id="method-capi_446275260a8f3a01"></a>
## `h264bsdIntra16x16Prediction`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `residual` | `@[][16]i32` | Residual transform blocks added to the predicted sample values. † |
| `above` | `@u8` | Already reconstructed upper-neighbour samples used for intra prediction. † |
| `left` | `@u8` | Already reconstructed left-neighbour samples used for intra prediction. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntra16x16Prediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 constrainedIntraPred )
```

**Native result:** `u32`.

**Call shape [`h264bsdIntra16x16Prediction`](../video.lm2#L502):**

```lm2
video\h264bsd\h264bsdIntra16x16Prediction(input_pMb input_data input_residual input_above input_left input_constrainedIntraPred)
```

<details>
<summary>Details from the library documentation</summary>

Function: Intra16x16Prediction

Functional description:
Perform intra 16x16 prediction mode for luma pixels and add
residual into prediction. The resulting luma pixels are
stored in macroblock array 'data'.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_intra_prediction.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-627)

Source: [h264bsd_intra_prediction.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-616) · [h264bsd_intra_prediction.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-58) · [LMX adapter: video.lm2:486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3ba0fd1fdcdb8fbf"></a>
## `h264bsdIntra4x4Prediction`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `mbLayer` | `@macroblockLayer_t` | Parsed macroblock-layer data containing prediction modes, motion information and residual coefficients. † |
| `above` | `@u8` | Already reconstructed upper-neighbour samples used for intra prediction. † |
| `left` | `@u8` | Already reconstructed left-neighbour samples used for intra prediction. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntra4x4Prediction ( mbStorage_t * pMb , u8 * data , macroblockLayer_t * mbLayer , u8 * above , u8 * left , u32 constrainedIntraPred )
```

**Native result:** `u32`.

**Call shape [`h264bsdIntra4x4Prediction`](../video.lm2#L546):**

```lm2
video\h264bsd\h264bsdIntra4x4Prediction(input_pMb input_data input_mbLayer input_above input_left input_constrainedIntraPred)
```

<details>
<summary>Details from the library documentation</summary>

Function: Intra4x4Prediction

Functional description:
Perform intra 4x4 prediction for luma pixels and add residual
into prediction. The resulting luma pixels are stored in
macroblock array 'data'. The intra 4x4 prediction mode for each
block is stored in 'pMb' structure.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_intra_prediction.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-701)

Source: [h264bsd_intra_prediction.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-689) · [h264bsd_intra_prediction.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-55) · [LMX adapter: video.lm2:529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-529)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4b894d0350c67b9c"></a>
## `h264bsdIntraChromaPrediction`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `residual` | `@[][16]i32` | Residual transform blocks added to the predicted sample values. † |
| `above` | `@u8` | Already reconstructed upper-neighbour samples used for intra prediction. † |
| `left` | `@u8` | Already reconstructed left-neighbour samples used for intra prediction. † |
| `predMode` | `u32` | Chroma intra-prediction mode selecting the directional or DC predictor. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntraChromaPrediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 predMode , u32 constrainedIntraPred )
```

**Native result:** `u32`.

**Call shape [`h264bsdIntraChromaPrediction`](../video.lm2#L524):**

```lm2
video\h264bsd\h264bsdIntraChromaPrediction(input_pMb input_data input_residual input_above input_left input_predMode input_constrainedIntraPred)
```

<details>
<summary>Details from the library documentation</summary>

Function: IntraChromaPrediction

Functional description:
Perform intra prediction for chroma pixels and add residual
into prediction. The resulting chroma pixels are stored in 'data'.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_intra_prediction.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-845)

Source: [h264bsd_intra_prediction.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-835) · [h264bsd_intra_prediction.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-61) · [LMX adapter: video.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d905bc8433842a0e"></a>
## `h264bsdIntraPrediction`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `mbLayer` | `@macroblockLayer_t` | Parsed macroblock-layer data containing prediction modes, motion information and residual coefficients. † |
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntraPrediction ( mbStorage_t * pMb , macroblockLayer_t * mbLayer , image_t * image , u32 mbNum , u32 constrainedIntraPred , u8 * data )
```

**Result:** HANTRO_OK     success
HANTRO_NOK    error in intra prediction

------------------------------------------------------------------------------

**Call shape [`h264bsdIntraPrediction`](../video.lm2#L481):**

```lm2
video\h264bsd\h264bsdIntraPrediction(input_pMb input_mbLayer input_image input_mbNum input_constrainedIntraPred input_data)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdIntraPrediction

Functional description:
Processes one intra macroblock. Performs intra prediction using
specified prediction mode. Writes the final macroblock
(prediction + residual) into the output image (image)

Inputs:
pMb           pointer to macroblock specific information
mbLayer       pointer to current macroblock data from stream
image         pointer to output image
mbNum         current macroblock number
constrainedIntraPred  flag specifying if neighbouring inter
macroblocks are used in intra prediction
data          pointer where output macroblock will be stored

Outputs:
pMb           structure is updated with current macroblock
image         current macroblock is written into image
data          current macroblock is stored here

</details>

**C implementation:** [h264bsd_intra_prediction.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-478)

Source: [h264bsd_intra_prediction.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-450) · [h264bsd_intra_prediction.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=en#line-52) · [LMX adapter: video.lm2:462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-462)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9d64f73680fc2cfa"></a>
## `h264bsdIsByteAligned`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsByteAligned ( strmData_t * )
```

**Result:** TRUE        stream is byte aligned
FALSE       stream is not byte aligned

------------------------------------------------------------------------------

**Call shape [`h264bsdIsByteAligned`](../video.lm2#L1824):**

```lm2
video\h264bsd\h264bsdIsByteAligned(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdIsByteAligned

Functional description:
Check if current stream position is byte aligned.

Inputs:
pStrmData   pointer to stream data structure

Outputs:
none

</details>

**C implementation:** [h264bsd_stream.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-230)

Source: [h264bsd_stream.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-211) · [h264bsd_stream.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-65) · [LMX adapter: video.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1816) · [h264bsd_stream.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-230)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_244dbf9ddb9f073f"></a>
## `h264bsdIsEndOfPicture`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsEndOfPicture ( storage_t * pStorage )
```

**Result:** HANTRO_TRUE        end of picture
HANTRO_FALSE       noup

------------------------------------------------------------------------------

**Call shape [`h264bsdIsEndOfPicture`](../video.lm2#L1724):**

```lm2
video\h264bsd\h264bsdIsEndOfPicture(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdIsEndOfPicture

Functional description:
Determine if the decoder is in the end of a picture. This
information is needed to determine when deblocking filtering
and reference picture marking processes should be performed.

If the decoder is processing primary slices the return value
is determined by checking the value of numDecodedMbs in the
storage. On the other hand, if the decoder is processing
redundant slices the numDecodedMbs may not contain valid
informationa and each macroblock has to be checked separately.

Inputs:
pStorage    pointer to storage structure

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-528)

Source: [h264bsd_storage.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-501) · [h264bsd_storage.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-161) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4ca6aeee957e07bd"></a>
## `h264bsdIsNeighbourAvailable`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `pNeighbour` | `@mbStorage_t` | H.264 macroblock state. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsNeighbourAvailable ( mbStorage_t * pMb , mbStorage_t * pNeighbour )
```

**Result:** TRUE    neighbour is available
FALSE   neighbour is not available

------------------------------------------------------------------------------

**Call shape [`h264bsdIsNeighbourAvailable`](../video.lm2#L1691):**

```lm2
video\h264bsd\h264bsdIsNeighbourAvailable(input_pMb input_pNeighbour)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdIsNeighbourAvailable

Functional description:
Check if neighbour macroblock is available. Neighbour macroblock
is considered available if it is within the picture and belongs
to the same slice as the current macroblock.

Inputs:
pMb         pointer to the current macroblock
pNeighbour  pointer to the neighbour macroblock

Outputs:
none

</details>

**C implementation:** [h264bsd_neighbour.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-370)

Source: [h264bsd_neighbour.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-348) · [h264bsd_neighbour.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-71) · [LMX adapter: video.lm2:1682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1682)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4f267c23a1fa8cd7"></a>
## `h264bsdIsStartOfPicture`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsStartOfPicture ( storage_t * pStorage )
```

**Result:** HANTRO_TRUE        new picture is starting
HANTRO_FALSE       not starting

------------------------------------------------------------------------------

**Call shape [`h264bsdIsStartOfPicture`](../video.lm2#L1732):**

```lm2
video\h264bsd\h264bsdIsStartOfPicture(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdIsStartOfPicture

Functional description:
Determine if the decoder is in the start of a picture. This
information is needed to decide if h264bsdActivateParamSets and
h264bsdCheckGapsInFrameNum functions should be called. Function
considers that new picture is starting if no slice headers
have been successfully decoded for the current access unit.

Inputs:
pStorage    pointer to storage structure

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-486)

Source: [h264bsd_storage.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-463) · [h264bsd_storage.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-160) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d0a5348bd356ca82"></a>
## `h264bsdMarkDecRefPic`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `mark` | `@decRefPicMarking_t` | Parsed reference-picture marking instructions controlling short- and long-term reference retention. † |
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `frameNum` | `u32` | Coded frame number assigned to the reference picture. † |
| `picOrderCnt` | `i32` | Picture-order count used to place the picture in display order. † |
| `isIdr` | `u32` | Flag indicating an instantaneous-decoder-refresh picture that resets reference-picture dependencies. † |
| `picId` | `u32` | Application-assigned picture identifier retained for later output. † |
| `numErrMbs` | `u32` | Number of erroneous macroblocks concealed in the picture. † |

**LMX result type:** `u32`.

```c
u32 h264bsdMarkDecRefPic ( dpbStorage_t * dpb , decRefPicMarking_t * mark , image_t * image , u32 frameNum , i32 picOrderCnt , u32 isIdr , u32 picId , u32 numErrMbs )
```

**Result:** HANTRO_OK   success
HANTRO_NOK  failure

------------------------------------------------------------------------------

**Call shape [`h264bsdMarkDecRefPic`](../video.lm2#L189):**

```lm2
video\h264bsd\h264bsdMarkDecRefPic(input_dpb input_mark input_image input_frameNum input_picOrderCnt input_isIdr input_picId input_numErrMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdMarkDecRefPic

Functional description:
Function to perform reference picture marking process. This
function should be called both for reference and non-reference
pictures.  Non-reference pictures shall have mark pointer set to
NULL.

Inputs:
dpb         pointer to the DPB data structure
mark        pointer to reference picture marking commands
image       pointer to current picture to be placed in the buffer
frameNum    frame number of the current picture
picOrderCnt picture order count for the current picture
isIdr       flag to indicate if the current picture is an
IDR picture
currentPicId    identifier for the current picture, from the
application, stored along with the picture
numErrMbs       number of concealed macroblocks in the current
picture, stored along with the picture

Outputs:
dpb         'buffer' modified, possible output frames placed into
'outBuf'

</details>

**C implementation:** [h264bsd_dpb.c:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-629)

Source: [h264bsd_dpb.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-596) · [h264bsd_dpb.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-130) · [LMX adapter: video.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-167)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:130 (h264bsd: h264bsdMarkDecRefPic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-130) · [LMX adapter: video.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-167)


<a id="method-capi_4def623b1bb73491"></a>
## `h264bsdMarkSliceCorrupted`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `firstMbInSlice` | `u32` | Address of the first macroblock in the slice being marked corrupted. † |

```c
void h264bsdMarkSliceCorrupted ( storage_t * pStorage , u32 firstMbInSlice )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdMarkSliceCorrupted`](../video.lm2#L744):**

```lm2
video\h264bsd\h264bsdMarkSliceCorrupted(input_pStorage input_firstMbInSlice)
```

<details>
<summary>Details from the library documentation</summary>

5.3  Function name: h264bsdMarkSliceCorrupted

Functional description:
Mark macroblocks of the slice corrupted. If lastMbAddr in the slice
storage is set -> picWidhtInMbs (or at least 10) macroblocks back
from  the lastMbAddr are marked corrupted. However, if lastMbAddr
is not set -> all macroblocks of the slice are marked.

Inputs:
pStorage        pointer to storage structure
firstMbInSlice  address of the first macroblock in the slice, this
identifies the slice to be marked corrupted

Outputs:
pStorage        mbStorage for the corrupted macroblocks updated

</details>

**C implementation:** [h264bsd_slice_data.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-298)

Source: [h264bsd_slice_data.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-275) · [h264bsd_slice_data.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=en#line-57) · [LMX adapter: video.lm2:736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-736)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_18db15f107ca08ac"></a>
## `h264bsdMatrixCoefficients`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdMatrixCoefficients ( storage_t * pStorage )
```

**Native result:** `u32`.

**Call shape [`h264bsdMatrixCoefficients`](../video.lm2#L1738):**

```lm2
video\h264bsd\h264bsdMatrixCoefficients(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdMatrixCoefficients

Functional description:
Get value of matrix_coefficients received in the VUI data

Inputs:
pStorage    pointer to storage structure

Outputs:
value of matrix_coefficients if received
2   otherwise (this is the default value)

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_decoder.c:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-928)

Source: [h264bsd_decoder.c:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-912) · [h264bsd_decoder.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-77) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:77 (h264bsd: h264bsdMatrixCoefficients)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-77) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_a460881b55ccd7a0"></a>
## `h264bsdMbPartPredMode`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `mbPartPredMode_e`.

```c
mbPartPredMode_e h264bsdMbPartPredMode ( mbType_e mbType )
```

**Native result:** `mbPartPredMode_e`.

**Call shape [`h264bsdMbPartPredMode`](../video.lm2#L146):**

```lm2
video\h264bsd\h264bsdMbPartPredMode(input_mbType)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdMbPartPredMode

Functional description:
Returns the prediction mode of a macroblock type

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_macroblock_layer.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-254)

Source: [h264bsd_macroblock_layer.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-245) · [h264bsd_macroblock_layer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-206) · [LMX adapter: video.lm2:140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-140)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2e010c3bc7e85ca7"></a>
## `h264bsdMoreRbspData`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdMoreRbspData ( strmData_t * strmData )
```

**Result:** HANTRO_TRUE    there is more data
HANTRO_FALSE   no more data

------------------------------------------------------------------------------

**Call shape [`h264bsdMoreRbspData`](../video.lm2#L1847):**

```lm2
video\h264bsd\h264bsdMoreRbspData(input_strmData)
```

<details>
<summary>Details from the library documentation</summary>

5.3  Function: h264bsdMoreRbspData

Functional description:
Check if there is more data in the current RBSP. The standard
defines this function so that there is more data if
-more than 8 bits left or
-last bits are not RBSP trailing bits

Inputs:
pStrmData   pointer to stream data structure

Outputs:
none

</details>

**C implementation:** [h264bsd_util.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-172)

Source: [h264bsd_util.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-150) · [h264bsd_util.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-172) · [LMX adapter: video.lm2:1839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7077fa7d821a036d"></a>
## `h264bsdNeighbour4x4BlockA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockA ( u32 blockIndex )
```

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockA`](../video.lm2#L1985):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockA(input_blockIndex)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNeighbour4x4BlockA

Functional description:
Get left neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

</details>

**C implementation:** [h264bsd_neighbour.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-242)

Source: [h264bsd_neighbour.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-224) · [h264bsd_neighbour.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-73) · [LMX adapter: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_441e5a3b61c0859f"></a>
## `h264bsdNeighbour4x4BlockB`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockB ( u32 blockIndex )
```

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockB`](../video.lm2#L1993):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockB(input_blockIndex)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNeighbour4x4BlockB

Functional description:
Get above neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

</details>

**C implementation:** [h264bsd_neighbour.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-273)

Source: [h264bsd_neighbour.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-255) · [h264bsd_neighbour.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-74) · [LMX adapter: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_da7708e07403da08"></a>
## `h264bsdNeighbour4x4BlockC`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockC ( u32 blockIndex )
```

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockC`](../video.lm2#L2001):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockC(input_blockIndex)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNeighbour4x4BlockC

Functional description:
Get above-right  neighbour of the block. Function returns pointer
to the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

</details>

**C implementation:** [h264bsd_neighbour.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-304)

Source: [h264bsd_neighbour.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-286) · [h264bsd_neighbour.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-75) · [LMX adapter: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7d5e1c50547e4214"></a>
## `h264bsdNeighbour4x4BlockD`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `const: @neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockD ( u32 blockIndex )
```

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockD`](../video.lm2#L2009):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockD(input_blockIndex)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNeighbour4x4BlockD

Functional description:
Get above-left neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

</details>

**C implementation:** [h264bsd_neighbour.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-335)

Source: [h264bsd_neighbour.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-317) · [h264bsd_neighbour.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=en#line-76) · [LMX adapter: video.lm2:1977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_5126d8296006af97"></a>
## `h264bsdNextMbAddress`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSliceGroupMap` | `@u32` | Map from macroblock addresses to slice-group identifiers. † |
| `picSizeInMbs` | `u32` | Total number of macroblocks in one picture. † |
| `currMbAddr` | `u32` | Current macroblock address after which the next member of the same slice group is sought. † |

**LMX result type:** `u32`.

```c
u32 h264bsdNextMbAddress ( u32 * pSliceGroupMap , u32 picSizeInMbs , u32 currMbAddr )
```

**Result:** address of the next macroblock
0   if none of the following macroblocks belong to same slice
group as currMbAddr

------------------------------------------------------------------------------

**Call shape [`h264bsdNextMbAddress`](../video.lm2#L1239):**

```lm2
video\h264bsd\h264bsdNextMbAddress(input_pSliceGroupMap input_picSizeInMbs input_currMbAddr)
```

<details>
<summary>Details from the library documentation</summary>

5.4  Function: h264bsdNextMbAddress

Functional description:
Get address of the next macroblock in the current slice group.

Inputs:
pSliceGroupMap      slice group for each macroblock
picSizeInMbs        size of the picture
currMbAddr          where to start

Outputs:
none

</details>

**C implementation:** [h264bsd_util.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-219)

Source: [h264bsd_util.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-197) · [h264bsd_util.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-174) · [LMX adapter: video.lm2:1228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c063a63c80af8cae"></a>
## `h264bsdNextOutputPicture`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `picId` | `@u32` | Receives the application-assigned identifier of the returned picture. † |
| `isIdrPic` | `@u32` | Receives whether the returned picture is an instantaneous-decoder-refresh picture. † |
| `numErrMbs` | `@u32` | Receives the number of concealed erroneous macroblocks in the returned picture. † |

**LMX result type:** `@u8`.

```c
u8 * h264bsdNextOutputPicture ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPicture`](../video.lm2#L692):**

```lm2
video\h264bsd\h264bsdNextOutputPicture(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNextOutputPicture

Functional description:
Get next output picture in display order.

Inputs:
pStorage    pointer to storage data structure

Outputs:
picId       identifier of the picture will be stored here
isIdrPic    IDR flag of the picture will be stored here
numErrMbs   number of concealed macroblocks in the picture
will be stored here

</details>

**C implementation:** [h264bsd_decoder.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-599)

Source: [h264bsd_decoder.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-577) · [h264bsd_decoder.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-69) · [LMX adapter: video.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-680)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:69 (h264bsd: h264bsdNextOutputPicture)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-69) · [LMX adapter: video.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-680)


<a id="method-capi_bf0a65bd2bc1c67e"></a>
## `h264bsdNextOutputPictureBGRA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `picId` | `@u32` | Receives the application-assigned identifier of the returned picture. † |
| `isIdrPic` | `@u32` | Receives whether the returned picture is an instantaneous-decoder-refresh picture. † |
| `numErrMbs` | `@u32` | Receives the number of concealed erroneous macroblocks in the returned picture. † |

**LMX result type:** `@u32`.

```c
u32 * h264bsdNextOutputPictureBGRA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureBGRA`](../video.lm2#L654):**

```lm2
video\h264bsd\h264bsdNextOutputPictureBGRA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNextOutputPictureRGBA

Functional description:
Get next output picture in display order, converted to BGRA.
BGRA is the color format most commonly used by Windows.

Inputs:
pStorage    pointer to storage data structure

Outputs:
picId       identifier of the picture will be stored here
isIdrPic    IDR flag of the picture will be stored here
numErrMbs   number of concealed macroblocks in the picture
will be stored here

</details>

**C implementation:** [h264bsd_decoder.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-690)

Source: [h264bsd_decoder.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-668) · [h264bsd_decoder.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-71) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:71 (h264bsd: h264bsdNextOutputPictureBGRA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-71) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)


<a id="method-capi_f7978bacba2f298c"></a>
## `h264bsdNextOutputPictureRGBA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `picId` | `@u32` | Receives the application-assigned identifier of the returned picture. † |
| `isIdrPic` | `@u32` | Receives whether the returned picture is an instantaneous-decoder-refresh picture. † |
| `numErrMbs` | `@u32` | Receives the number of concealed erroneous macroblocks in the returned picture. † |

**LMX result type:** `@u32`.

```c
u32 * h264bsdNextOutputPictureRGBA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureRGBA`](../video.lm2#L665):**

```lm2
video\h264bsd\h264bsdNextOutputPictureRGBA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNextOutputPictureRGBA

Functional description:
Get next output picture in display order, converted to RGBA.
RGBA is the color format most commonly used by OpenGL.

Inputs:
pStorage    pointer to storage data structure

Outputs:
picId       identifier of the picture will be stored here
isIdrPic    IDR flag of the picture will be stored here
numErrMbs   number of concealed macroblocks in the picture
will be stored here

</details>

**C implementation:** [h264bsd_decoder.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-648)

Source: [h264bsd_decoder.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-626) · [h264bsd_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-70) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:70 (h264bsd: h264bsdNextOutputPictureRGBA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-70) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)


<a id="method-capi_15de9c4d105ffd52"></a>
## `h264bsdNextOutputPictureYCbCrA`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `picId` | `@u32` | Receives the application-assigned identifier of the returned picture. † |
| `isIdrPic` | `@u32` | Receives whether the returned picture is an instantaneous-decoder-refresh picture. † |
| `numErrMbs` | `@u32` | Receives the number of concealed erroneous macroblocks in the returned picture. † |

**LMX result type:** `@u32`.

```c
u32 * h264bsdNextOutputPictureYCbCrA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )
```

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureYCbCrA`](../video.lm2#L676):**

```lm2
video\h264bsd\h264bsdNextOutputPictureYCbCrA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNextOutputPictureYCbCrA

Functional description:
Get next output picture in display order, converted to YCbCrA.
YCbCrA is a 4:4:4 format that uses u32 pixels where the MSB is alpha.

Inputs:
pStorage    pointer to storage data structure

Outputs:
picId       identifier of the picture will be stored here
isIdrPic    IDR flag of the picture will be stored here
numErrMbs   number of concealed macroblocks in the picture
will be stored here

</details>

**C implementation:** [h264bsd_decoder.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-732)

Source: [h264bsd_decoder.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-710) · [h264bsd_decoder.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-72) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:72 (h264bsd: h264bsdNextOutputPictureYCbCrA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-72) · [LMX adapter: video.lm2:642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-642)


<a id="method-capi_8c122af9a1d95035"></a>
## `h264bsdNumMbPart`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdNumMbPart ( mbType_e mbType )
```

**Native result:** `u32`.

**Call shape [`h264bsdNumMbPart`](../video.lm2#L156):**

```lm2
video\h264bsd\h264bsdNumMbPart(input_mbType)
```

<a id="worked-capi_8c122af9a1d95035"></a>
**LMX example · `h264bsdNumMbPart`**

Collect the inputs of `h264bsdNumMbPart` in one method description.

```lm2
ReadH264bsdNumMbPart:
    video\h264bsd\mbType_e: mbType
    return: video\h264bsd\u32
    run:
        return: video\h264bsd\h264bsdNumMbPart(mbType)
```

Calling `run` yields a `u32` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNumMbPart

Functional description:
Returns the amount of macroblock partitions in a macroblock type

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_macroblock_layer.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-282)

Source: [h264bsd_macroblock_layer.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-273) · [h264bsd_macroblock_layer.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-195) · [LMX adapter: video.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-150)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4d9d9dcc53e87aab"></a>
## `h264bsdNumSubMbPart`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `subMbType` | `subMbType_e` | Coded sub-macroblock type determining its partitions and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdNumSubMbPart ( subMbType_e subMbType )
```

**Native result:** `u32`.

**Call shape [`h264bsdNumSubMbPart`](../video.lm2#L1960):**

```lm2
video\h264bsd\h264bsdNumSubMbPart(input_subMbType)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdNumSubMbPart

Functional description:
Returns the amount of sub-partitions in a sub-macroblock type

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_macroblock_layer.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-318)

Source: [h264bsd_macroblock_layer.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-309) · [h264bsd_macroblock_layer.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-196) · [LMX adapter: video.lm2:1954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_286216f5492e4d39"></a>
## `h264bsdPicHeight`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPicHeight ( storage_t * pStorage )
```

**Result:** picture width
0 if parameters sets not yet activated

------------------------------------------------------------------------------

**Call shape [`h264bsdPicHeight`](../video.lm2#L1746):**

```lm2
video\h264bsd\h264bsdPicHeight(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdPicHeight

Functional description:
Get height of the picture in macroblocks

Inputs:
pStorage    pointer to storage data structure

Outputs:
none

</details>

**C implementation:** [h264bsd_decoder.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-806)

Source: [h264bsd_decoder.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-787) · [h264bsd_decoder.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-75) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:75 (h264bsd: h264bsdPicHeight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-75) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_6d5be7998ad2af01"></a>
## `h264bsdPicWidth`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPicWidth ( storage_t * pStorage )
```

**Result:** picture width
0 if parameters sets not yet activated

------------------------------------------------------------------------------

**Call shape [`h264bsdPicWidth`](../video.lm2#L1754):**

```lm2
video\h264bsd\h264bsdPicWidth(input_pStorage)
```

<a id="worked-capi_6d5be7998ad2af01"></a>
**LMX example · `h264bsdPicWidth`**

Collect the inputs of `h264bsdPicWidth` in one method description.

```lm2
ReadH264bsdPicWidth:
    @video\h264bsd\storage_t: pStorage
    return: video\h264bsd\u32
    run:
        return: video\h264bsd\h264bsdPicWidth(pStorage)
```

Calling `run` yields a `u32` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdPicWidth

Functional description:
Get width of the picture in macroblocks

Inputs:
pStorage    pointer to storage data structure

Outputs:
none

</details>

**C implementation:** [h264bsd_decoder.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-771)

Source: [h264bsd_decoder.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-752) · [h264bsd_decoder.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-74) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:74 (h264bsd: h264bsdPicWidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-74) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_dc0ed52d2cdfae7c"></a>
## `h264bsdPredModeIntra16x16`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPredModeIntra16x16 ( mbType_e mbType )
```

**Native result:** `u32`.

**Call shape [`h264bsdPredModeIntra16x16`](../video.lm2#L162):**

```lm2
video\h264bsd\h264bsdPredModeIntra16x16(input_mbType)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdPredModeIntra16x16

Functional description:
Returns the prediction mode for intra 16x16 macroblock.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_macroblock_layer.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-919)

Source: [h264bsd_macroblock_layer.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-910) · [h264bsd_macroblock_layer.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-204) · [LMX adapter: video.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-150)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e25035e4e205a74f"></a>
## `h264bsdPredictSamples`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `mv` | `@mv_t` | Motion vector selecting the reference-sample position for this partition. † |
| `refPic` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `xA` | `u32` | Horizontal pixel coordinate of the current macroblock. † |
| `yA` | `u32` | Vertical pixel coordinate of the current macroblock. † |
| `partX` | `u32` | Horizontal offset of the predicted partition inside the macroblock. † |
| `partY` | `u32` | Vertical offset of the predicted partition inside the macroblock. † |
| `partWidth` | `u32` | Width in samples of the predicted partition. † |
| `partHeight` | `u32` | Height in samples of the predicted partition. † |

```c
void h264bsdPredictSamples ( u8 * data , mv_t * mv , image_t * refPic , u32 xA , u32 yA , u32 partX , u32 partY , u32 partWidth , u32 partHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdPredictSamples`](../video.lm2#L1260):**

```lm2
video\h264bsd\h264bsdPredictSamples(input_data input_mv input_refPic input_xA input_yA input_partX input_partY input_partWidth input_partHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdPredictSamples

Functional description:
This function reconstructs a prediction for a macroblock partition. The prediction is either copied or interpolated using the reference
frame and the motion vector. Both luminance and chrominance parts are
predicted.

The prediction is stored in given macroblock array (data).

Inputs:
data          pointer to macroblock array (384 bytes) for output
mv            pointer to motion vector used for prediction
refPic        pointer to reference picture structure
xA            x-coordinate for current macroblock
yA            y-coordinate for current macroblock
partX         x-offset for partition in macroblock
partY         y-offset for partition in macroblock
partWidth     width of partition
partHeight    height of partition
Outputs:
data          macroblock array (16x16+8x8+8x8) where predicted
partition is stored at correct position

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_reconstruct.c:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1818)

Source: [h264bsd_reconstruct.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1793) · [h264bsd_reconstruct.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-52) · [LMX adapter: video.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_reconstruct.h:52 (h264bsd: h264bsdPredictSamples)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=en#line-52) · [LMX adapter: video.lm2:1244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1244)


<a id="method-capi_7601d609de7ec625"></a>
## `h264bsdProcessBlock`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@i32` | In/out transform coefficients replaced by inverse-scaled and transformed residual data. † |
| `qp` | `u32` | Quantization parameter used for inverse scaling of the residual coefficients. † |
| `skip` | `u32` | Nonzero skips coefficient zero when its DC component is processed separately. † |
| `coeffMap` | `u32` | Low 16 bits mark nonzero coefficients, with bit i corresponding to coefficient i. † |

**LMX result type:** `u32`.

```c
u32 h264bsdProcessBlock ( i32 * data , u32 qp , u32 skip , u32 coeffMap )
```

**Result:** HANTRO_OK       success
HANTRO_NOK      processed data not in valid range [-512, 511]

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessBlock`](../video.lm2#L309):**

```lm2
video\h264bsd\h264bsdProcessBlock(input_data input_qp input_skip input_coeffMap)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdProcessBlock

Functional description:
Function performs inverse zig-zag scan, inverse scaling and
inverse transform for a luma or a chroma residual block

Inputs:
data            pointer to data to be processed
qp              quantization parameter
skip            skip processing of data[0], set to non-zero value
if dc coeff hanled separately
coeffMap        16 lsb's indicate which coeffs are non-zero,
bit 0 (lsb) for coeff 0, bit 1 for coeff 1 etc.

Outputs:
data            processed data

</details>

**C implementation:** [h264bsd_transform.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-97)

Source: [h264bsd_transform.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-73) · [h264bsd_transform.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-50) · [LMX adapter: video.lm2:297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-297)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3d41c472e7d9f2f5"></a>
## `h264bsdProcessChromaDc`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@i32` | In/out transform coefficients replaced by inverse-scaled and transformed residual data. † |
| `qp` | `u32` | Quantization parameter used for inverse scaling of the residual coefficients. † |

```c
void h264bsdProcessChromaDc ( i32 * data , u32 qp )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessChromaDc`](../video.lm2#L284):**

```lm2
video\h264bsd\h264bsdProcessChromaDc(input_data input_qp)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdProcessChromaDc

Functional description:
Function performs inverse transform and inverse scaling for a
chroma DC coefficients block

Inputs:
data            pointer to data to be processed
qp              quantization parameter

Outputs:
data            processed data

</details>

**C implementation:** [h264bsd_transform.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-359)

Source: [h264bsd_transform.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-340) · [h264bsd_transform.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-52) · [LMX adapter: video.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-276)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c41a555846e8967f"></a>
## `h264bsdProcessLumaDc`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@i32` | In/out transform coefficients replaced by inverse-scaled and transformed residual data. † |
| `qp` | `u32` | Quantization parameter used for inverse scaling of the residual coefficients. † |

```c
void h264bsdProcessLumaDc ( i32 * data , u32 qp )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessLumaDc`](../video.lm2#L292):**

```lm2
video\h264bsd\h264bsdProcessLumaDc(input_data input_qp)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdProcessLumaDc

Functional description:
Function performs inverse zig-zag scan, inverse transform and
inverse scaling for a luma DC coefficients block

Inputs:
data            pointer to data to be processed
qp              quantization parameter

Outputs:
data            processed data

</details>

**C implementation:** [h264bsd_transform.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-255)

Source: [h264bsd_transform.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-236) · [h264bsd_transform.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=en#line-51) · [LMX adapter: video.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-276)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_615725e872c3fa2a"></a>
## `h264bsdProfile`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdProfile ( storage_t * pStorage )
```

**Native result:** `u32`.

**Call shape [`h264bsdProfile`](../video.lm2#L1760):**

```lm2
video\h264bsd\h264bsdProfile(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdProfile

Functional description:
Get profile information from active SPS

Inputs:
pStorage    pointer to storage structure

Outputs:
profile   current profile

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_decoder.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1084)

Source: [h264bsd_decoder.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1070) · [h264bsd_decoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-86) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:86 (h264bsd: h264bsdProfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-86) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_caa7d5da9a81d948"></a>
## `h264bsdRbspTrailingBits`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdRbspTrailingBits ( strmData_t * strmData )
```

**Result:** HANTRO_OK      RBSP trailing bits found
HANTRO_NOK     otherwise

------------------------------------------------------------------------------

**Call shape [`h264bsdRbspTrailingBits`](../video.lm2#L1855):**

```lm2
video\h264bsd\h264bsdRbspTrailingBits(input_strmData)
```

<details>
<summary>Details from the library documentation</summary>

5.2  Function: h264bsdRbspTrailingBits

Functional description:
Check Raw Byte Stream Payload (RBSP) trailing bits, i.e. stuffing.
Rest of the current byte (whole byte if allready byte aligned)
in the stream buffer shall contain a '1' bit followed by zero or
more '0' bits.

Inputs:
pStrmData   pointer to stream data structure

Outputs:
none

</details>

**C implementation:** [h264bsd_util.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-124)

Source: [h264bsd_util.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-102) · [h264bsd_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-170) · [LMX adapter: video.lm2:1839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72f3c6d65475bb8e"></a>
## `h264bsdReorderRefPicList`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `order` | `@refPicListReordering_t` | Slice-header instructions specifying changes to the reference-picture list order. † |
| `currFrameNum` | `u32` | Current coded frame number used to interpret relative reference-picture numbers. † |
| `numRefIdxActive` | `u32` | Number of active reference-picture indices available to the slice. † |

**LMX result type:** `u32`.

```c
u32 h264bsdReorderRefPicList ( dpbStorage_t * dpb , refPicListReordering_t * order , u32 currFrameNum , u32 numRefIdxActive )
```

**Result:** HANTRO_OK      success
HANTRO_NOK     if non-existing pictures referred to in the
reordering commands

------------------------------------------------------------------------------

**Call shape [`h264bsdReorderRefPicList`](../video.lm2#L208):**

```lm2
video\h264bsd\h264bsdReorderRefPicList(input_dpb input_order input_currFrameNum input_numRefIdxActive)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdReorderRefPicList

Functional description:
Function to perform reference picture list reordering based on
reordering commands received in the slice header. See details
of the process in the H.264 standard.

Inputs:
dpb             pointer to dpb storage structure
order           pointer to reordering commands
currFrameNum    current frame number
numRefIdxActive number of active reference indices for current
picture

Outputs:
dpb             'list' field of the structure reordered

</details>

**C implementation:** [h264bsd_dpb.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-225)

Source: [h264bsd_dpb.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-199) · [h264bsd_dpb.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-124) · [LMX adapter: video.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-194)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:124 (h264bsd: h264bsdReorderRefPicList)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-124) · [LMX adapter: video.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-194)


<a id="method-capi_c1d16e32da79d3d5"></a>
## `h264bsdResetDpb`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `picSizeInMbs` | `u32` | Total number of macroblocks in one picture. † |
| `dpbSize` | `u32` | Length or extent of the data referenced by `dpb`. † |
| `numRefFrames` | `u32` | Maximum number of reference pictures retained by the decoded-picture buffer. † |
| `maxFrameNum` | `u32` | Frame-number modulus defining the coded frame-number range and wraparound. † |
| `noReordering` | `u32` | Nonzero disables display-order reordering of decoded pictures. † |

**LMX result type:** `u32`.

```c
u32 h264bsdResetDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )
```

**Native result:** `u32`.

**Call shape [`h264bsdResetDpb`](../video.lm2#L271):**

```lm2
video\h264bsd\h264bsdResetDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdResetDpb

Functional description:
Function to reset DPB. This function should be called when an IDR
slice (other than the first) activates new sequence parameter set.
Function calls h264bsdFreeDpb to free old allocated memories and
h264bsdInitDpb to re-initialize the DPB. Same inputs, outputs and
returns as for h264bsdInitDpb.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_dpb.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1061)

Source: [h264bsd_dpb.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1048) · [h264bsd_dpb.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-110) · [LMX adapter: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_dpb.h:110 (h264bsd: h264bsdResetDpb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=en#line-110) · [LMX adapter: video.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-246)


<a id="method-capi_6045a21513f85652"></a>
## `h264bsdResetStorage`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdResetStorage ( storage_t * pStorage )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdResetStorage`](../video.lm2#L1804):**

```lm2
video\h264bsd\h264bsdResetStorage(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdResetStorage

Functional description:
Reset contents of the storage. This should be called before
processing of new image is started.

Inputs:
pStorage    pointer to storage structure

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-441)

Source: [h264bsd_storage.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-421) · [h264bsd_storage.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-159) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_183b82f896aae20d"></a>
## `h264bsdSampleAspectRatio`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `sarWidth` | `@u32` | Receives the horizontal component of the sample-aspect-ratio pair. † |
| `sarHeight` | `@u32` | Receives the vertical component of the sample-aspect-ratio pair. † |

```c
void h264bsdSampleAspectRatio ( storage_t * pStorage , u32 * sarWidth , u32 * sarHeight )
```

**Native result:** `void`.

**Call shape [`h264bsdSampleAspectRatio`](../video.lm2#L637):**

```lm2
video\h264bsd\h264bsdSampleAspectRatio(input_pStorage input_sarWidth input_sarHeight)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdSampleAspectRatio

Functional description:
Get aspect ratio received in the VUI data

Inputs:
pStorage    pointer to storage structure

Outputs:
sarWidth    sample aspect ratio height
sarHeight   sample aspect ratio width

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_decoder.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1019)

Source: [h264bsd_decoder.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1003) · [h264bsd_decoder.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-80) · [LMX adapter: video.lm2:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-629)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:80 (h264bsd: h264bsdSampleAspectRatio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-80) · [LMX adapter: video.lm2:629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-629)


<a id="method-capi_01bb584f85f220df"></a>
## `h264bsdSetCurrImageMbPointers`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |

```c
void h264bsdSetCurrImageMbPointers ( image_t * image , u32 mbNum )
```

**Result:** none
------------------------------------------------------------------------------

**Call shape [`h264bsdSetCurrImageMbPointers`](../video.lm2#L361):**

```lm2
video\h264bsd\h264bsdSetCurrImageMbPointers(input_image input_mbNum)
```

<details>
<summary>Details from the library documentation</summary>

5.5  Function: h264bsdSetCurrImageMbPointers

Functional description:
Set luma and chroma pointers in image_t for current MB

Inputs:
image       Current image
mbNum       number of current MB

Outputs:
none

</details>

**C implementation:** [h264bsd_util.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-265)

Source: [h264bsd_util.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-248) · [h264bsd_util.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=en#line-176) · [LMX adapter: video.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-353)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8e743eec98933d86"></a>
## `h264bsdShowBits32`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdShowBits32 ( strmData_t * pStrmData )
```

**Result:** bits read from stream

------------------------------------------------------------------------------

**Call shape [`h264bsdShowBits32`](../video.lm2#L1835):**

```lm2
video\h264bsd\h264bsdShowBits32(input_pStrmData)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdShowBits32

Functional description:
Read 32 bits from the stream buffer. Buffer is left as it is, i.e.
no bits are removed. First bit read from the stream is the MSB of
the return value. If there is not enough bits in the buffer ->
bits beyong the end of the stream are set to '0' in the return
value.

Input:
pStrmData   pointer to stream data structure

Output:
none

</details>

**C implementation:** [h264bsd_stream.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-116)

Source: [h264bsd_stream.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-94) · [h264bsd_stream.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=en#line-61) · [LMX adapter: video.lm2:1828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1828)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f9ff8ff378b7025d"></a>
## `h264bsdShutdown`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdShutdown ( storage_t * pStorage )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdShutdown`](../video.lm2#L1811):**

```lm2
video\h264bsd\h264bsdShutdown(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdShutdown

Functional description:
Shutdown a decoder instance. Function frees all the memories
allocated for the decoder instance.

Inputs:
pStorage    pointer to storage data structure

</details>

**C implementation:** [h264bsd_decoder.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-534)

Source: [h264bsd_decoder.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-517) · [h264bsd_decoder.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-67) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:67 (h264bsd: h264bsdShutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-67) · [LMX adapter: video.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1778)


<a id="method-capi_4c539e78770fd624"></a>
## `h264bsdStorePicParamSet`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdStorePicParamSet ( storage_t * pStorage , picParamSet_t * pPicParamSet )
```

**Result:** HANTRO_OK                success
MEMORY_ALLOCATION_ERROR  failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdStorePicParamSet`](../video.lm2#L609):**

```lm2
video\h264bsd\h264bsdStorePicParamSet(input_pStorage input_pPicParamSet)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdStorePicParamSet

Functional description:
Store picture parameter set into the storage. If active PPS is
overwritten -> check if active SPS changes and if it does -> set
parameters to force reactivation of parameter sets

Inputs:
pStorage        pointer to storage structure
pPicParamSet    pointer to param set to be stored

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-210)

Source: [h264bsd_storage.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-188) · [h264bsd_storage.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-163) · [LMX adapter: video.lm2:599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_09fdf163378b50fa"></a>
## `h264bsdStoreSeqParamSet`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdStoreSeqParamSet ( storage_t * pStorage , seqParamSet_t * pSeqParamSet )
```

**Result:** HANTRO_OK                success
MEMORY_ALLOCATION_ERROR  failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdStoreSeqParamSet`](../video.lm2#L624):**

```lm2
video\h264bsd\h264bsdStoreSeqParamSet(input_pStorage input_pSeqParamSet)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdStoreSeqParamSet

Functional description:
Store sequence parameter set into the storage. If active SPS is
overwritten -> check if contents changes and if it does, set
parameters to force reactivation of parameter sets

Inputs:
pStorage        pointer to storage structure
pSeqParamSet    pointer to param set to be stored

Outputs:
none

</details>

**C implementation:** [h264bsd_storage.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-127)

Source: [h264bsd_storage.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-104) · [h264bsd_storage.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-162) · [LMX adapter: video.lm2:614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e48290d94100ed56"></a>
## `h264bsdSubMbPartMode`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `subMbType` | `subMbType_e` | Coded sub-macroblock type determining its partitions and prediction mode. † |

**LMX result type:** `subMbPartMode_e`.

```c
subMbPartMode_e h264bsdSubMbPartMode ( subMbType_e subMbType )
```

**Native result:** `subMbPartMode_e`.

**Call shape [`h264bsdSubMbPartMode`](../video.lm2#L1950):**

```lm2
video\h264bsd\h264bsdSubMbPartMode(input_subMbType)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdSubMbPartMode

Functional description:
Returns the macroblock's sub-partition mode.

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_macroblock_layer.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-1433)

Source: [h264bsd_macroblock_layer.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-1424) · [h264bsd_macroblock_layer.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=en#line-198) · [LMX adapter: video.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_88a711d626c8030a"></a>
## `h264bsdValidParamSets`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdValidParamSets ( storage_t * pStorage )
```

**Native result:** `u32`.

**Call shape [`h264bsdValidParamSets`](../video.lm2#L1766):**

```lm2
video\h264bsd\h264bsdValidParamSets(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdValidParamSets

Functional description:
Check if any valid SPS/PPS combination exists in the storage.
Function tries each PPS in the buffer and checks if corresponding
SPS exists and calls CheckPps to determine if the PPS conforms
to image dimensions of the SPS.

Inputs:
pStorage    pointer to storage structure

Outputs:
HANTRO_OK   there is at least one valid combination
HANTRO_NOK  no valid combinations found

------------------------------------------------------------------------------

</details>

**C implementation:** [h264bsd_storage.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-863)

Source: [h264bsd_storage.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-843) · [h264bsd_storage.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=en#line-174) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2dfffe7cd461e528"></a>
## `h264bsdVideoRange`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdVideoRange ( storage_t * pStorage )
```

**Result:** 1   video_full_range_flag received and value is 1
0   otherwise

------------------------------------------------------------------------------

**Call shape [`h264bsdVideoRange`](../video.lm2#L1774):**

```lm2
video\h264bsd\h264bsdVideoRange(input_pStorage)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdVideoRange

Functional description:
Get value of video_full_range_flag received in the VUI data.

Inputs:
pStorage    pointer to storage structure

</details>

**C implementation:** [h264bsd_decoder.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-893)

Source: [h264bsd_decoder.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-877) · [h264bsd_decoder.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-76) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [C source: h264bsd_decoder.h:76 (h264bsd: h264bsdVideoRange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=en#line-76) · [LMX adapter: video.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-1708)


<a id="method-capi_d31a2e527fceba26"></a>
## `h264bsdWriteMacroblock`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `data` | `@u8` | Reconstructed macroblock sample array to copy into the output picture. † |

```c
void h264bsdWriteMacroblock ( image_t * image , u8 * data )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdWriteMacroblock`](../video.lm2#L333):**

```lm2
video\h264bsd\h264bsdWriteMacroblock(input_image input_data)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdWriteMacroblock

Functional description:
Write one macroblock into the image. Both luma and chroma
components will be written at the same time.

Inputs:
data    pointer to macroblock data to be written, 256 values for
luma followed by 64 values for both chroma components

Outputs:
image   pointer to the image where the macroblock will be written

</details>

**C implementation:** [h264bsd_image.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-81)

Source: [h264bsd_image.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-61) · [h264bsd_image.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=en#line-61) · [LMX adapter: video.lm2:325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_15865c2a605ca3ba"></a>
## `h264bsdWriteOutputBlocks`

------------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |
| `data` | `@u8` | Reconstructed macroblock sample array to copy into the output picture. † |
| `residual` | `@[][16]i32` | Residual transform blocks added to the predicted sample values. † |

```c
void h264bsdWriteOutputBlocks ( image_t * image , u32 mbNum , u8 * data , i32 residual [ ] [ 16 ] )
```

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdWriteOutputBlocks`](../video.lm2#L378):**

```lm2
video\h264bsd\h264bsdWriteOutputBlocks(input_image input_mbNum input_data input_residual)
```

<details>
<summary>Details from the library documentation</summary>

Function: h264bsdWriteOutputBlocks

Functional description:
Write one macroblock into the image. Prediction for the macroblock
and the residual are given separately and will be combined while
writing the data to the image

Inputs:
data        pointer to macroblock prediction data, 256 values for
luma followed by 64 values for both chroma components
mbNum       number of the macroblock
residual    pointer to residual data, 16 16-element arrays for luma
followed by 4 16-element arrays for both chroma
components

Outputs:
image       pointer to the image where the data will be written

</details>

**C implementation:** [h264bsd_image.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-172)

Source: [h264bsd_image.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-147) · [h264bsd_image.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=en#line-64) · [LMX adapter: video.lm2:366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)
