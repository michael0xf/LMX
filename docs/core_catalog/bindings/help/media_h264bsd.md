# media:h264bsd — method reference

Pinned source version: `42bcb5d753ad86d84903354bf3c68423c28adb7b`. License: Apache-2.0 AND MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`abs`](../video.lm2#L96):**

```lm2
video\h264bsd\abs(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h264bsd_util.h:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L178)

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

**Call shape [`clip`](../video.lm2#L109):**

```lm2
video\h264bsd\clip(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h264bsd_util.h:179](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L179)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_30389ad9f77b4304"></a>
## `h264bsdActivateParamSets`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      non-existing or invalid param set combination,
trying to change SPS with non-IDR picture
MEMORY_ALLOCATION_ERROR     failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdActivateParamSets`](../video.lm2#L838):**

```lm2
video\h264bsd\h264bsdActivateParamSets(input_pStorage input_ppsId input_isIdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-297)

Source: [h264bsd_storage.c:265](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L265) · [h264bsd_storage.h:164](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L164)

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

Source: [h264bsd_decoder.h:88](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdAlloc](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)


<a id="method-capi_c493a317820c48d2"></a>
## `h264bsdAllocateDpbImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

**LMX result type:** `@u8`.

```c
u8 * h264bsdAllocateDpbImage ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

Function: h264bsdAllocateDpbImage

Functional description:
function to allocate memory for a image. This function does not
really allocate any memory but reserves one of the buffer
positions for decoding of current picture

**Result:** pointer to memory area for the image

------------------------------------------------------------------------------

**Call shape [`h264bsdAllocateDpbImage`](../video.lm2#L1734):**

```lm2
video\h264bsd\h264bsdAllocateDpbImage(input_dpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-878)

Source: [h264bsd_dpb.c:863](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L863) · [h264bsd_dpb.h:120](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdAllocateDpbImage](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)


<a id="method-capi_579f9a88f15a1e05"></a>
## `h264bsdCheckAccessUnitBoundary`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK           success
HANTRO_NOK          failure, invalid stream data
PARAM_SET_ERROR     invalid param set usage

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckAccessUnitBoundary`](../video.lm2#L928):**

```lm2
video\h264bsd\h264bsdCheckAccessUnitBoundary(input_strm input_nuNext input_storage input_accessUnitBoundaryFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-626)

Source: [h264bsd_storage.c:591](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L591) · [h264bsd_storage.h:168](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L168)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_0db8ed298694531d"></a>
## `h264bsdCheckDeltaPicOrderCnt`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK               success
HANTRO_NOK              invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckDeltaPicOrderCnt`](../video.lm2#L1017):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCnt(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderPresentFlag input_deltaPicOrderCnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1158)

Source: [h264bsd_slice_header.c:1132](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1132) · [h264bsd_slice_header.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L166)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1174148e5fbc6891"></a>
## `h264bsdCheckDeltaPicOrderCntBottom`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckDeltaPicOrderCntBottom`](../video.lm2#L977):**

```lm2
video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(input_pStrmData input_pSeqParamSet input_nalUnitType input_deltaPicOrderCntBottom)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1051)

Source: [h264bsd_slice_header.c:1027](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1027) · [h264bsd_slice_header.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_81591d8beefe24c3"></a>
## `h264bsdCheckFrameNum`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckFrameNum`](../video.lm2#L1232):**

```lm2
video\h264bsd\h264bsdCheckFrameNum(input_pStrmData input_maxFrameNum input_frameNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-791)

Source: [h264bsd_slice_header.c:768](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L768) · [h264bsd_slice_header.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_854002bebf34e96e"></a>
## `h264bsdCheckGapsInFrameNum`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK   success
HANTRO_NOK  error in sliding window reference picture marking or
frameNum equal to previous reference frame used for
a reference picture

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckGapsInFrameNum`](../video.lm2#L277):**

```lm2
video\h264bsd\h264bsdCheckGapsInFrameNum(input_dpb input_frameNum input_isRefPic input_gapsAllowed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1245)

Source: [h264bsd_dpb.c:1216](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1216) · [h264bsd_dpb.h:140](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCheckGapsInFrameNum](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)


<a id="method-capi_6db9ea50442da3cf"></a>
## `h264bsdCheckIdrPicId`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckIdrPicId`](../video.lm2#L1215):**

```lm2
video\h264bsd\h264bsdCheckIdrPicId(input_pStrmData input_maxFrameNum input_nalUnitType input_idrPicId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-866)

Source: [h264bsd_slice_header.c:842](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L842) · [h264bsd_slice_header.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e9dd66b725dd4ab7"></a>
## `h264bsdCheckPicOrderCntLsb`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckPicOrderCntLsb`](../video.lm2#L996):**

```lm2
video\h264bsd\h264bsdCheckPicOrderCntLsb(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderCntLsb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-951)

Source: [h264bsd_slice_header.c:927](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L927) · [h264bsd_slice_header.h:154](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_cf139f0a061b16fd"></a>
## `h264bsdCheckPpsId`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `ppsId` | `@u32` | Receives the picture-parameter-set identifier referenced by the slice. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckPpsId ( strmData_t * pStrmData , u32 * ppsId )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckPpsId`](../video.lm2#L1110):**

```lm2
video\h264bsd\h264bsdCheckPpsId(input_pStrmData input_ppsId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-731)

Source: [h264bsd_slice_header.c:709](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L709) · [h264bsd_slice_header.h:141](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fefd7a42662d0e33"></a>
## `h264bsdCheckPriorPicsFlag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `noOutputOfPriorPicsFlag` | `@u32` | Receives the flag suppressing output of pictures preceding the refresh picture. † |
| `pStrmData` | `@const_strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@const_seqParamSet_t` | H.264 sequence parameter set. † |
| `pPicParamSet` | `@const_picParamSet_t` | H.264 picture parameter set. † |
| `nalUnitType` | `nalUnitType_e` | NAL-unit category controlling which slice-header fields are present. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckPriorPicsFlag ( u32 * noOutputOfPriorPicsFlag , const strmData_t * pStrmData , const seqParamSet_t * pSeqParamSet , const picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType )
```

lint -e715 disable lint info nalUnitType not referenced

**Native result:** `u32`.

**Call shape [`h264bsdCheckPriorPicsFlag`](../video.lm2#L1251):**

```lm2
video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1400)

Source: [h264bsd_slice_header.c:1399](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1399) · [h264bsd_slice_header.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L180)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7b562c93a5e8138e"></a>
## `h264bsdCheckRedundantPicCnt`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckRedundantPicCnt`](../video.lm2#L1038):**

```lm2
video\h264bsd\h264bsdCheckRedundantPicCnt(input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType input_redundantPicCnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-1262)

Source: [h264bsd_slice_header.c:1237](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1237) · [h264bsd_slice_header.h:173](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_90e7a9011b0c9f94"></a>
## `h264bsdCheckValidParamSets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCheckValidParamSets ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdCheckValidParamSets

Functional description:
Check if any valid parameter set combinations (SPS/PPS) exists.

Inputs:
pStorage    pointer to storage structure

**Result:** 1       at least one valid SPS/PPS combination found
0       no valid param set combinations found

------------------------------------------------------------------------------

**Call shape [`h264bsdCheckValidParamSets`](../video.lm2#L1797):**

```lm2
video\h264bsd\h264bsdCheckValidParamSets(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-864)

Source: [h264bsd_decoder.c:847](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L847) · [h264bsd_decoder.h:82](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCheckValidParamSets](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)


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

**Call shape [`h264bsdClearMbLayer`](../video.lm2#L433):**

```lm2
video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [h264bsd_macroblock_layer.h:208](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6bc174804c2ab2a4"></a>
## `h264bsdCompareSeqParamSets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSps1` | `@seqParamSet_t` | H.264 sequence parameter set. † |
| `pSps2` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCompareSeqParamSets ( seqParamSet_t * pSps1 , seqParamSet_t * pSps2 )
```

------------------------------------------------------------------------------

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

**Native result:** `u32`.

**Call shape [`h264bsdCompareSeqParamSets`](../video.lm2#L1784):**

```lm2
video\h264bsd\h264bsdCompareSeqParamSets(input_pSps1 input_pSps2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_seq_param_set.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-509)

Source: [h264bsd_seq_param_set.c:492](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L492) · [h264bsd_seq_param_set.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L84)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c7d4a661db36e98d"></a>
## `h264bsdComputeSliceGroupMap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `sliceGroupChangeCycle` | `u32` | Slice-group change-cycle value controlling the current dynamic slice-group map. † |

```c
void h264bsdComputeSliceGroupMap ( storage_t * pStorage , u32 sliceGroupChangeCycle )
```

------------------------------------------------------------------------------

Function: h264bsdComputeSliceGroupMap

Functional description:
Compute slice group map. Just call h264bsdDecodeSliceGroupMap with
appropriate parameters.

Inputs:
pStorage                pointer to storage structure
sliceGroupChangeCycle

Outputs:
none

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdComputeSliceGroupMap`](../video.lm2#L820):**

```lm2
video\h264bsd\h264bsdComputeSliceGroupMap(input_pStorage input_sliceGroupChangeCycle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-576)

Source: [h264bsd_storage.c:556](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L556) · [h264bsd_storage.h:165](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_01075c0dd3ed3069"></a>
## `h264bsdConceal`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK

------------------------------------------------------------------------------

**Call shape [`h264bsdConceal`](../video.lm2#L635):**

```lm2
video\h264bsd\h264bsdConceal(input_pStorage input_currImage input_sliceType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_conceal.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=en#line-124)

Source: [h264bsd_conceal.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.c#L61) · [h264bsd_conceal.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_98a5337727438e35"></a>
## `h264bsdConvertToBGRA`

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

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToBGRA`](../video.lm2#L1619):**

```lm2
video\h264bsd\h264bsdConvertToBGRA(input_width input_height input_data input_pOutput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1244)

Source: [h264bsd_decoder.c:1219](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1219) · [h264bsd_decoder.h:92](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)


<a id="method-capi_264231cb63c00539"></a>
## `h264bsdConvertToRGBA`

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

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToRGBA`](../video.lm2#L1629):**

```lm2
video\h264bsd\h264bsdConvertToRGBA(input_width input_height input_data input_pOutput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1163)

Source: [h264bsd_decoder.c:1138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1138) · [h264bsd_decoder.h:91](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)


<a id="method-capi_29584b41e7b9e2a0"></a>
## `h264bsdConvertToYCbCrA`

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

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdConvertToYCbCrA`](../video.lm2#L1639):**

```lm2
video\h264bsd\h264bsdConvertToYCbCrA(input_width input_height input_data input_pOutput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1324)

Source: [h264bsd_decoder.c:1300](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1300) · [h264bsd_decoder.h:93](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdConvertToYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)


<a id="method-capi_d95083c99fbd0633"></a>
## `h264bsdCountLeadingZeros`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `u32` | Bit pattern whose most significant zero run is counted within the selected width. † |
| `length` | `u32` | Number of low-order bits forming the inspected bit field, at most 32. † |

**LMX result type:** `u32`.

```c
u32 h264bsdCountLeadingZeros ( u32 value , u32 length )
```

------------------------------------------------------------------------------

5.1  Function: h264bsdCountLeadingZeros

Functional description:
Count leading zeros in a code word. Code word is assumed to be
right-aligned, last bit of the code word in the lsb of the value.

Inputs:
value   code word
length  number of bits in the code word

Outputs:
none

**Result:** number of leading zeros in the code word

------------------------------------------------------------------------------

**Call shape [`h264bsdCountLeadingZeros`](../video.lm2#L2088):**

```lm2
video\h264bsd\h264bsdCountLeadingZeros(input_value input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_util.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-81)

Source: [h264bsd_util.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L61) · [h264bsd_util.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L166)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_439d7a02394763d4"></a>
## `h264bsdCroppingParams`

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

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdCroppingParams`](../video.lm2#L759):**

```lm2
video\h264bsd\h264bsdCroppingParams(input_pStorage input_croppingFlag input_left input_width input_top input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-970)

Source: [h264bsd_decoder.c:947](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L947) · [h264bsd_decoder.h:78](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdCroppingParams](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)


<a id="method-capi_c1b625c2f0adf553"></a>
## `h264bsdDecode`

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

------------------------------------------------------------------------------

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

**Result:** H264BSD_RDY             decoding finished, nothing special
H264BSD_PIC_RDY         decoding of a picture finished
H264BSD_HDRS_RDY        param sets activated, information like
picture dimensions etc can be read
H264BSD_ERROR           error in decoding
H264BSD_PARAM_SET_ERROR serius error in decoding, failed to
activate param sets

------------------------------------------------------------------------------

**Call shape [`h264bsdDecode`](../video.lm2#L782):**

```lm2
video\h264bsd\h264bsdDecode(input_pStorage input_byteStrm input_len input_picId input_readBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-152)

Source: [h264bsd_decoder.c:115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L115) · [h264bsd_decoder.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdDecode](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)


<a id="method-capi_178837f759e78f26"></a>
## `h264bsdDecodeExpGolombMapped`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombMapped`](../video.lm2#L1157):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombMapped(input_pStrmData input_value input_isIntra)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_vlc.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-302)

Source: [h264bsd_vlc.c:278](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L278) · [h264bsd_vlc.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a0d615548b14b32e"></a>
## `h264bsdDecodeExpGolombSigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@i32` | Receives the integer decoded from the selected Exp-Golomb representation. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombSigned ( strmData_t * pStrmData , i32 * value )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombSigned`](../video.lm2#L853):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombSigned(input_pStrmData input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_vlc.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-232)

Source: [h264bsd_vlc.c:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L203) · [h264bsd_vlc.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_79617c18407b9545"></a>
## `h264bsdDecodeExpGolombTruncated`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombTruncated`](../video.lm2#L1141):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombTruncated(input_pStrmData input_value input_greaterThanOne)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_vlc.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-365)

Source: [h264bsd_vlc.c:333](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L333) · [h264bsd_vlc.h:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_a886825cfffaf152"></a>
## `h264bsdDecodeExpGolombUnsigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `value` | `@u32` | Receives the integer decoded from the selected Exp-Golomb representation. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeExpGolombUnsigned ( strmData_t * pStrmData , u32 * value )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, no valid code word found, note exception
with BIG_CODE_NUM

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeExpGolombUnsigned`](../video.lm2#L1124):**

```lm2
video\h264bsd\h264bsdDecodeExpGolombUnsigned(input_pStrmData input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_vlc.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=en#line-105)

Source: [h264bsd_vlc.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L71) · [h264bsd_vlc.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f127c7289ff61b3f"></a>
## `h264bsdDecodeMacroblock`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK     success
HANTRO_NOK    error in macroblock decoding

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeMacroblock`](../video.lm2#L498):**

```lm2
video\h264bsd\h264bsdDecodeMacroblock(input_pMb input_pMbLayer input_currImage input_dpb input_qpY input_mbNum input_constrainedIntraPredFlag input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-965)

Source: [h264bsd_macroblock_layer.c:938](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L938) · [h264bsd_macroblock_layer.h:200](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1d8d36d391e6dd1d"></a>
## `h264bsdDecodeMacroblockLayer`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK         success
HANTRO_NOK        end of stream or error in stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeMacroblockLayer`](../video.lm2#L894):**

```lm2
video\h264bsd\h264bsdDecodeMacroblockLayer(input_pStrmData input_pMbLayer input_pMb input_sliceType input_numRefIdxActive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-134)

Source: [h264bsd_macroblock_layer.c:112](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L112) · [h264bsd_macroblock_layer.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L191)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_6f60c16618fc31a5"></a>
## `h264bsdDecodeNalUnit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pNalUnit` | `@nalUnit_t` | Receives the parsed NAL header, including unit type and reference-picture priority. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeNalUnit ( strmData_t * pStrmData , nalUnit_t * pNalUnit )
```

------------------------------------------------------------------------------

Function name: h264bsdDecodeNalUnit

Functional description:
Decode NAL unit header information

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pNalUnit        NAL unit header information is stored here

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid NAL unit header information

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeNalUnit`](../video.lm2#L909):**

```lm2
video\h264bsd\h264bsdDecodeNalUnit(input_pStrmData input_pNalUnit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_nal_unit.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=en#line-69)

Source: [h264bsd_nal_unit.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.c#L50) · [h264bsd_nal_unit.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f39c65f309ebcf44"></a>
## `h264bsdDecodePicOrderCnt`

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

------------------------------------------------------------------------------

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

**Result:** picture order count

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodePicOrderCnt`](../video.lm2#L619):**

```lm2
video\h264bsd\h264bsdDecodePicOrderCnt(input_poc input_sps input_sliceHeader input_pNalUnit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_pic_order_cnt.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=en#line-80)

Source: [h264bsd_pic_order_cnt.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.c#L50) · [h264bsd_pic_order_cnt.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_be94eaeff1db64dd"></a>
## `h264bsdDecodePicParamSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodePicParamSet ( strmData_t * pStrmData , picParamSet_t * pPicParamSet )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, invalid information or end of stream
MEMORY_ALLOCATION_ERROR for memory allocation failure

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodePicParamSet`](../video.lm2#L943):**

```lm2
video\h264bsd\h264bsdDecodePicParamSet(input_pStrmData input_pPicParamSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_pic_param_set.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=en#line-90)

Source: [h264bsd_pic_param_set.c:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.c#L59) · [h264bsd_pic_param_set.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_020e9d6074e0b5d6"></a>
## `h264bsdDecodeResidualBlockCavlc`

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

------------------------------------------------------------------------------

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

**Result:** numCoeffs             on bits [4,11] if successful
coeffMap              on bits [16,31] if successful, this is bit map
where each bit indicates if the corresponding
coefficient was zero (0) or non-zero (1)
HANTRO_NOK            end of stream or error in stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeResidualBlockCavlc`](../video.lm2#L873):**

```lm2
video\h264bsd\h264bsdDecodeResidualBlockCavlc(input_pStrmData input_coeffLevel input_nc input_maxNumCoeff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_cavlc.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=en#line-749)

Source: [h264bsd_cavlc.c:724](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.c#L724) · [h264bsd_cavlc.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_797ef26fa893361f"></a>
## `h264bsdDecodeSeiMessage`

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

------------------------------------------------------------------------------

Function: h264bsdDecodeSeiMessage

Functional description:
<++>
Inputs:
<++>
Outputs:
<++>

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdDecodeSeiMessage`](../video.lm2#L1055):**

```lm2
video\h264bsd\h264bsdDecodeSeiMessage(input_pStrmData input_pSeqParamSet input_pSeiMessage input_numSliceGroups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_sei.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=en#line-179)

Source: [h264bsd_sei.c:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.c#L166) · [h264bsd_sei.h:246](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.h#L246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e90b532a937a7790"></a>
## `h264bsdDecodeSeqParamSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeSeqParamSet ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      failure, invalid information or end of stream
MEMORY_ALLOCATION_ERROR for memory allocation failure

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSeqParamSet`](../video.lm2#L958):**

```lm2
video\h264bsd\h264bsdDecodeSeqParamSet(input_pStrmData input_pSeqParamSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_seq_param_set.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=en#line-84)

Source: [h264bsd_seq_param_set.c:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L60) · [h264bsd_seq_param_set.h:81](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L81)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9ba2b212d6e708d9"></a>
## `h264bsdDecodeSliceData`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceData`](../video.lm2#L1095):**

```lm2
video\h264bsd\h264bsdDecodeSliceData(input_pStrmData input_pStorage input_currImage input_pSliceHeader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_data.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-86)

Source: [h264bsd_slice_data.c:56](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L56) · [h264bsd_slice_data.h:54](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L54)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_b543ee9a4291dc61"></a>
## `h264bsdDecodeSliceGroupMap`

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

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceGroupMap`](../video.lm2#L1270):**

```lm2
video\h264bsd\h264bsdDecodeSliceGroupMap(input_map input_pps input_sliceGroupChangeCycle input_picWidth input_picHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_group_map.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=en#line-504)

Source: [h264bsd_slice_group_map.c:480](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.c#L480) · [h264bsd_slice_group_map.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c50b0b5fcf92f1b4"></a>
## `h264bsdDecodeSliceHeader`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data or end of stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeSliceHeader`](../video.lm2#L1076):**

```lm2
video\h264bsd\h264bsdDecodeSliceHeader(input_pStrmData input_pSliceHeader input_pSeqParamSet input_pPicParamSet input_pNalUnit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_header.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=en#line-96)

Source: [h264bsd_slice_header.c:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L74) · [h264bsd_slice_header.h:135](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_1617ef3ec9108f8f"></a>
## `h264bsdDecodeVuiParameters`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `pVuiParameters` | `@vuiParameters_t` | Destination for video usability information, including aspect ratio, colour, timing and buffering fields. † |

**LMX result type:** `u32`.

```c
u32 h264bsdDecodeVuiParameters ( strmData_t * pStrmData , vuiParameters_t * pVuiParameters )
```

------------------------------------------------------------------------------

Function: h264bsdDecodeVuiParameters

Functional description:
Decode VUI parameters from the stream. See standard for details.

Inputs:
pStrmData       pointer to stream data structure

Outputs:
pVuiParameters  decoded information is stored here

**Result:** HANTRO_OK       success
HANTRO_NOK      invalid stream data or end of stream

------------------------------------------------------------------------------

**Call shape [`h264bsdDecodeVuiParameters`](../video.lm2#L1172):**

```lm2
video\h264bsd\h264bsdDecodeVuiParameters(input_pStrmData input_pVuiParameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_vui.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=en#line-82)

Source: [h264bsd_vui.c:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.c#L63) · [h264bsd_vui.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.h#L127)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_56edf3d82b3b6999"></a>
## `h264bsdDpbOutputPicture`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

**LMX result type:** `@dpbOutPicture_t`.

```c
dpbOutPicture_t * h264bsdDpbOutputPicture ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

Function: h264bsdDpbOutputPicture

Functional description:
Function to get next display order picture from the output buffer.

**Result:** pointer to output picture structure, NULL if no pictures to
display

------------------------------------------------------------------------------

**Call shape [`h264bsdDpbOutputPicture`](../video.lm2#L1722):**

```lm2
video\h264bsd\h264bsdDpbOutputPicture(input_dpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1473)

Source: [h264bsd_dpb.c:1460](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1460) · [h264bsd_dpb.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdDpbOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)


<a id="method-capi_425f413b59555bf9"></a>
## `h264bsdExtractNalUnit`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      error in byte stream

------------------------------------------------------------------------------

**Call shape [`h264bsdExtractNalUnit`](../video.lm2#L1602):**

```lm2
video\h264bsd\h264bsdExtractNalUnit(input_pByteStream input_len input_pStrmData input_readBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_byte_stream.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=en#line-81)

Source: [h264bsd_byte_stream.c:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.c#L52) · [h264bsd_byte_stream.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7a04e6c7054e3e58"></a>
## `h264bsdFillBlock`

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

------------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape [`h264bsdFillBlock`](../video.lm2#L1457):**

```lm2
video\h264bsd\h264bsdFillBlock(input_ref input_fill input_x0 input_y0 input_width input_height input_blockWidth input_blockHeight input_fillScanLength)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2244)

Source: [h264bsd_reconstruct.c:2222](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2222) · [h264bsd_reconstruct.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFillBlock](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)


<a id="method-capi_69a14b56f2011420"></a>
## `h264bsdFillRow7`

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

------------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape [`h264bsdFillRow7`](../video.lm2#L1331):**

```lm2
video\h264bsd\h264bsdFillRow7(input_ref input_fill input_left input_center input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-2192)

Source: [h264bsd_reconstruct.c:2174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2174) · [h264bsd_reconstruct.h:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFillRow7](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)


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

**Call shape [`h264bsdFilterPicture`](../video.lm2#L362):**

```lm2
video\h264bsd\h264bsdFilterPicture(input_image input_mb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [h264bsd_deblocking.c:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-575) · [h264bsd_deblocking.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=en#line-1775)

Source: [h264bsd_deblocking.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_deblocking.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8868a3288054e45a"></a>
## `h264bsdFlushBits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `numBits` | `u32` | Number of bits to consume from the encoded stream. † |

**LMX result type:** `u32`.

```c
u32 h264bsdFlushBits ( strmData_t * pStrmData , u32 numBits )
```

------------------------------------------------------------------------------

Function: h264bsdFlushBits

Functional description:
Remove bits from the stream buffer

Input:
pStrmData       pointer to stream data structure
numBits         number of bits to remove

Output:
none

**Result:** HANTRO_OK       success
END_OF_STREAM   not enough bits left

------------------------------------------------------------------------------

**Call shape [`h264bsdFlushBits`](../video.lm2#L1187):**

```lm2
video\h264bsd\h264bsdFlushBits(input_pStrmData input_numBits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_stream.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-189)

Source: [h264bsd_stream.c:169](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L169) · [h264bsd_stream.h:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3f1b68bc2b3b62eb"></a>
## `h264bsdFlushBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdFlushBuffer ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdFlushBuffer

Functional description:
Flush the decoded picture buffer, see dpb.c for details

Inputs:
pStorage    pointer to storage data structure

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdFlushBuffer`](../video.lm2#L1864):**

```lm2
video\h264bsd\h264bsdFlushBuffer(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-834)

Source: [h264bsd_decoder.c:822](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L822) · [h264bsd_decoder.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFlushBuffer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)


<a id="method-capi_acc63da2101fb572"></a>
## `h264bsdFlushDpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdFlushDpb ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

Function: h264bsdFlushDpb

Functional description:
Function to flush the DPB. Function puts all pictures needed for
display into the output buffer. This function shall be called in
the end of the stream to obtain pictures buffered for display
re-ordering purposes.

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdFlushDpb`](../video.lm2#L1743):**

```lm2
video\h264bsd\h264bsdFlushDpb(input_dpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1501)

Source: [h264bsd_dpb.c:1489](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1489) · [h264bsd_dpb.h:145](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFlushDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)


<a id="method-capi_c7c21b60f0282daa"></a>
## `h264bsdFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdFree ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function name: h264bsdFree

Functional description:
Free storage for a decoder

Inputs:
pStorage            pointer to storage structure

Outputs:
none

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdFree`](../video.lm2#L1871):**

```lm2
video\h264bsd\h264bsdFree(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1133)

Source: [h264bsd_decoder.c:1115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1115) · [h264bsd_decoder.h:89](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFree](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)


<a id="method-capi_6c972a1f804afe88"></a>
## `h264bsdFreeDpb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdFreeDpb ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

Function: h264bsdFreeDpb

Functional description:
Function to free memories reserved for the DPB.

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdFreeDpb`](../video.lm2#L1749):**

```lm2
video\h264bsd\h264bsdFreeDpb(input_dpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1524)

Source: [h264bsd_dpb.c:1515](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1515) · [h264bsd_dpb.h:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdFreeDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)


<a id="method-capi_d9def4e63af4b46b"></a>
## `h264bsdGetBits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |
| `numBits` | `u32` | Number of bits to consume from the encoded stream. † |

**LMX result type:** `u32`.

```c
u32 h264bsdGetBits ( strmData_t * pStrmData , u32 numBits )
```

------------------------------------------------------------------------------

Function: h264bsdGetBits

Functional description:
Read and remove bits from the stream buffer.

Input:
pStrmData   pointer to stream data structure
numBits     number of bits to read

Output:
none

**Result:** bits read from stream
END_OF_STREAM if not enough bits left

------------------------------------------------------------------------------

**Call shape [`h264bsdGetBits`](../video.lm2#L1196):**

```lm2
video\h264bsd\h264bsdGetBits(input_pStrmData input_numBits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_stream.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-73)

Source: [h264bsd_stream.c:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L53) · [h264bsd_stream.h:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L59)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_fdbe85514e459fad"></a>
## `h264bsdGetNeighbourMb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `neighbour` | `neighbourMb_e` | Relative neighbour position selecting the macroblock to inspect. † |

**LMX result type:** `@mbStorage_t`.

```c
mbStorage_t * h264bsdGetNeighbourMb ( mbStorage_t * pMb , neighbourMb_e neighbour )
```

------------------------------------------------------------------------------

Function: h264bsdGetNeighbourMb

Functional description:
Get pointer to neighbour macroblock.

Inputs:
pMb         pointer to macroblock structure of the macroblock
whose neighbour is wanted
neighbour   indicates which neighbour is wanted

Outputs:
none

**Result:** pointer to neighbour macroblock
NULL if not available

------------------------------------------------------------------------------

**Call shape [`h264bsdGetNeighbourMb`](../video.lm2#L448):**

```lm2
video\h264bsd\h264bsdGetNeighbourMb(input_pMb input_neighbour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-199)

Source: [h264bsd_neighbour.c:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L178) · [h264bsd_neighbour.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_687c36def289e346"></a>
## `h264bsdGetNeighbourPels`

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

------------------------------------------------------------------------------

Function: h264bsdGetNeighbourPels

Functional description:
Get pixel values from neighbouring macroblocks into 'above'
and 'left' arrays.

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdGetNeighbourPels`](../video.lm2#L391):**

```lm2
video\h264bsd\h264bsdGetNeighbourPels(input_image input_above input_left input_mbNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_intra_prediction.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-545)

Source: [h264bsd_intra_prediction.c:535](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L535) · [h264bsd_intra_prediction.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_dfcb44ba833de815"></a>
## `h264bsdGetRefPicData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |
| `index` | `u32` | Index selecting a reference picture from the decoded-picture buffer. † |

**LMX result type:** `@u8`.

```c
u8 * h264bsdGetRefPicData ( dpbStorage_t * dpb , u32 index )
```

------------------------------------------------------------------------------

Function: h264bsdGetRefPicData

Functional description:
Function to get reference picture data from the reference picture
list

**Result:** pointer to desired reference picture data
NULL if invalid index or non-existing picture referred

------------------------------------------------------------------------------

**Call shape [`h264bsdGetRefPicData`](../video.lm2#L257):**

```lm2
video\h264bsd\h264bsdGetRefPicData(input_dpb input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-847)

Source: [h264bsd_dpb.c:833](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L833) · [h264bsd_dpb.h:122](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdGetRefPicData](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)


<a id="method-capi_e999410b22010c2b"></a>
## `h264bsdInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `noOutputReordering` | `u32` | Nonzero disables display-order reordering of decoded pictures. † |

**LMX result type:** `u32`.

```c
u32 h264bsdInit ( storage_t * pStorage , u32 noOutputReordering )
```

------------------------------------------------------------------------------

Function name: h264bsdInit

Functional description:
Initialize the decoder.

Inputs:
noOutputReordering  flag to indicate the decoder that it does not
have to perform reordering of display images.

Outputs:
pStorage            pointer to initialized storage structure

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInit`](../video.lm2#L808):**

```lm2
video\h264bsd\h264bsdInit(input_pStorage input_noOutputReordering)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-90)

Source: [h264bsd_decoder.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L71) · [h264bsd_decoder.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInit](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)


<a id="method-capi_ad7b814ea506c5d5"></a>
## `h264bsdInitDpb`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
MEMORY_ALLOCATION_ERROR if memory allocation failed

------------------------------------------------------------------------------

**Call shape [`h264bsdInitDpb`](../video.lm2#L300):**

```lm2
video\h264bsd\h264bsdInitDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-981)

Source: [h264bsd_dpb.c:951](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L951) · [h264bsd_dpb.h:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInitDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)


<a id="method-capi_22238c7504f53c6d"></a>
## `h264bsdInitMbNeighbours`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMbStorage` | `@mbStorage_t` | H.264 macroblock state. † |
| `picWidth` | `u32` | Picture width measured in macroblocks. † |
| `picSizeInMbs` | `u32` | Total number of macroblocks in one picture. † |

```c
void h264bsdInitMbNeighbours ( mbStorage_t * pMbStorage , u32 picWidth , u32 picSizeInMbs )
```

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitMbNeighbours`](../video.lm2#L601):**

```lm2
video\h264bsd\h264bsdInitMbNeighbours(input_pMbStorage input_picWidth input_picSizeInMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-128)

Source: [h264bsd_neighbour.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L104) · [h264bsd_neighbour.h:66](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L66)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72a3187b4728ae36"></a>
## `h264bsdInitRefPicList`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dpb` | `@dpbStorage_t` | Decoded-picture buffer holding reference and output pictures. † |

```c
void h264bsdInitRefPicList ( dpbStorage_t * dpb )
```

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitRefPicList`](../video.lm2#L1756):**

```lm2
video\h264bsd\h264bsdInitRefPicList(input_dpb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1105)

Source: [h264bsd_dpb.c:1084](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1084) · [h264bsd_dpb.h:118](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInitRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)


<a id="method-capi_43ea02b036cd194e"></a>
## `h264bsdInitStorage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdInitStorage ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function name: h264bsdInitStorage

Functional description:
Initialize storage structure. Sets contents of the storage to '0'
except for the active parameter set ids, which are initialized
to invalid values.

Inputs:

Outputs:
pStorage    initialized data stored here

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdInitStorage`](../video.lm2#L1878):**

```lm2
video\h264bsd\h264bsdInitStorage(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-87)

Source: [h264bsd_storage.c:68](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L68) · [h264bsd_storage.h:158](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L158)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_28e37bd1f0987b97"></a>
## `h264bsdInterPrediction`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK     success
HANTRO_NOK    error in motion vector prediction

------------------------------------------------------------------------------

**Call shape [`h264bsdInterPrediction`](../video.lm2#L471):**

```lm2
video\h264bsd\h264bsdInterPrediction(input_pMb input_pMbLayer input_dpb input_mbNum input_image input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [h264bsd_inter_prediction.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-198) · [h264bsd_inter_prediction.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=en#line-361)

Source: [h264bsd_inter_prediction.c:171](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.c#L171) · [h264bsd_inter_prediction.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.h#L53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_292820b9aef5ab22"></a>
## `h264bsdInterpolateChromaHor`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateChromaHor

Functional description:
This function performs chroma interpolation in horizontal direction.
Overfilling is done only if needed. Reference image (pRef) is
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

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaHor`](../video.lm2#L1407):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHor(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_chromaPartWidth input_chromaPartHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-109)

Source: [h264bsd_reconstruct.c:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L86) · [h264bsd_reconstruct.h:83](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaHor](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)


<a id="method-capi_8a07b90eb85010f2"></a>
## `h264bsdInterpolateChromaHorVer`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateChromaHorVer

Functional description:
This function performs chroma interpolation in horizontal and
vertical direction. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock's chrominance (predPartChroma)

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaHorVer`](../video.lm2#L1583):**

```lm2
video\h264bsd\h264bsdInterpolateChromaHorVer(input_ref input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-301)

Source: [h264bsd_reconstruct.c:289](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L289) · [h264bsd_reconstruct.h:105](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaHorVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)


<a id="method-capi_abc96977cdd27008"></a>
## `h264bsdInterpolateChromaVer`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateChromaVer

Functional description:
This function performs chroma interpolation in vertical direction.
Overfilling is done only if needed. Reference image (pRef) is
read at correct position and the predicted part is written to
macroblock's chrominance (predPartChroma)

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdInterpolateChromaVer`](../video.lm2#L1432):**

```lm2
video\h264bsd\h264bsdInterpolateChromaVer(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_yFrac input_chromaPartWidth input_chromaPartHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-205)

Source: [h264bsd_reconstruct.c:193](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L193) · [h264bsd_reconstruct.h:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateChromaVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)


<a id="method-capi_329ffed4f5c73b8b"></a>
## `h264bsdInterpolateHorHalf`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateHorHalf

Functional description:
Function to perform horizontal interpolation of pixel position 'b'
for a block. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock array (mb)

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdInterpolateHorHalf`](../video.lm2#L1355):**

```lm2
video\h264bsd\h264bsdInterpolateHorHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-742)

Source: [h264bsd_reconstruct.c:730](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L730) · [h264bsd_reconstruct.h:138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)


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

**Call shape [`h264bsdInterpolateHorQuarter`](../video.lm2#L1481):**

```lm2
video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-865)

Source: [h264bsd_reconstruct.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)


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

**Call shape [`h264bsdInterpolateHorVerQuarter`](../video.lm2#L1518):**

```lm2
video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1003)

Source: [h264bsd_reconstruct.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateHorVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)


<a id="method-capi_20e234fad4438fd9"></a>
## `h264bsdInterpolateMidHalf`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateMidHalf

Functional description:
Function to perform horizontal and vertical interpolation of pixel
position 'j' for a block. Overfilling is done only if needed.
Reference image (ref) is read at correct position and the predicted
part is written to macroblock array (mb)

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdInterpolateMidHalf`](../video.lm2#L1368):**

```lm2
video\h264bsd\h264bsdInterpolateMidHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1209)

Source: [h264bsd_reconstruct.c:1197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1197) · [h264bsd_reconstruct.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)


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

**Call shape [`h264bsdInterpolateMidHorQuarter`](../video.lm2#L1494):**

```lm2
video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:1599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1599)

Source: [h264bsd_reconstruct.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)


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

**Call shape [`h264bsdInterpolateMidVerQuarter`](../video.lm2#L1542):**

```lm2
video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1395)

Source: [h264bsd_reconstruct.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateMidVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)


<a id="method-capi_b712f13b26b16e2b"></a>
## `h264bsdInterpolateVerHalf`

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

------------------------------------------------------------------------------

Function: h264bsdInterpolateVerHalf

Functional description:
Function to perform vertical interpolation of pixel position 'h'
for a block. Overfilling is done only if needed. Reference
image (ref) is read at correct position and the predicted part
is written to macroblock array (mb)

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdInterpolateVerHalf`](../video.lm2#L1381):**

```lm2
video\h264bsd\h264bsdInterpolateVerHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-490)

Source: [h264bsd_reconstruct.c:478](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L478) · [h264bsd_reconstruct.h:117](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateVerHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)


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

**Call shape [`h264bsdInterpolateVerQuarter`](../video.lm2#L1555):**

```lm2
video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-608)

Source: [h264bsd_reconstruct.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdInterpolateVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)


<a id="method-capi_446275260a8f3a01"></a>
## `h264bsdIntra16x16Prediction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `residual` | `i32_array_array_16` | Residual transform blocks added to the predicted sample values. † |
| `above` | `@u8` | Already reconstructed upper-neighbour samples used for intra prediction. † |
| `left` | `@u8` | Already reconstructed left-neighbour samples used for intra prediction. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntra16x16Prediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 constrainedIntraPred )
```

------------------------------------------------------------------------------

Function: Intra16x16Prediction

Functional description:
Perform intra 16x16 prediction mode for luma pixels and add
residual into prediction. The resulting luma pixels are
stored in macroblock array 'data'.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdIntra16x16Prediction`](../video.lm2#L542):**

```lm2
video\h264bsd\h264bsdIntra16x16Prediction(input_pMb input_data input_residual input_above input_left input_constrainedIntraPred)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_intra_prediction.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-627)

Source: [h264bsd_intra_prediction.c:616](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L616) · [h264bsd_intra_prediction.h:58](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3ba0fd1fdcdb8fbf"></a>
## `h264bsdIntra4x4Prediction`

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

------------------------------------------------------------------------------

Function: Intra4x4Prediction

Functional description:
Perform intra 4x4 prediction for luma pixels and add residual
into prediction. The resulting luma pixels are stored in
macroblock array 'data'. The intra 4x4 prediction mode for each
block is stored in 'pMb' structure.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdIntra4x4Prediction`](../video.lm2#L586):**

```lm2
video\h264bsd\h264bsdIntra4x4Prediction(input_pMb input_data input_mbLayer input_above input_left input_constrainedIntraPred)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_intra_prediction.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-701)

Source: [h264bsd_intra_prediction.c:689](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L689) · [h264bsd_intra_prediction.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4b894d0350c67b9c"></a>
## `h264bsdIntraChromaPrediction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `data` | `@u8` | Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. † |
| `residual` | `i32_array_array_16` | Residual transform blocks added to the predicted sample values. † |
| `above` | `@u8` | Already reconstructed upper-neighbour samples used for intra prediction. † |
| `left` | `@u8` | Already reconstructed left-neighbour samples used for intra prediction. † |
| `predMode` | `u32` | Chroma intra-prediction mode selecting the directional or DC predictor. † |
| `constrainedIntraPred` | `u32` | Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIntraChromaPrediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 predMode , u32 constrainedIntraPred )
```

------------------------------------------------------------------------------

Function: IntraChromaPrediction

Functional description:
Perform intra prediction for chroma pixels and add residual
into prediction. The resulting chroma pixels are stored in 'data'.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdIntraChromaPrediction`](../video.lm2#L565):**

```lm2
video\h264bsd\h264bsdIntraChromaPrediction(input_pMb input_data input_residual input_above input_left input_predMode input_constrainedIntraPred)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_intra_prediction.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-845)

Source: [h264bsd_intra_prediction.c:835](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L835) · [h264bsd_intra_prediction.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L61)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d905bc8433842a0e"></a>
## `h264bsdIntraPrediction`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK     success
HANTRO_NOK    error in intra prediction

------------------------------------------------------------------------------

**Call shape [`h264bsdIntraPrediction`](../video.lm2#L521):**

```lm2
video\h264bsd\h264bsdIntraPrediction(input_pMb input_mbLayer input_image input_mbNum input_constrainedIntraPred input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_intra_prediction.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=en#line-478)

Source: [h264bsd_intra_prediction.c:450](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L450) · [h264bsd_intra_prediction.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_9d64f73680fc2cfa"></a>
## `h264bsdIsByteAligned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsByteAligned ( strmData_t * )
```

------------------------------------------------------------------------------

Function: h264bsdIsByteAligned

Functional description:
Check if current stream position is byte aligned.

Inputs:
pStrmData   pointer to stream data structure

Outputs:
none

**Result:** TRUE        stream is byte aligned
FALSE       stream is not byte aligned

------------------------------------------------------------------------------

**Call shape [`h264bsdIsByteAligned`](../video.lm2#L1905):**

```lm2
video\h264bsd\h264bsdIsByteAligned(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_stream.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-230)

Source: [h264bsd_stream.c:211](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L211) · [h264bsd_stream.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L65) · [h264bsd_stream.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_stream.c#L230)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_244dbf9ddb9f073f"></a>
## `h264bsdIsEndOfPicture`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsEndOfPicture ( storage_t * pStorage )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_TRUE        end of picture
HANTRO_FALSE       noup

------------------------------------------------------------------------------

**Call shape [`h264bsdIsEndOfPicture`](../video.lm2#L1805):**

```lm2
video\h264bsd\h264bsdIsEndOfPicture(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-528)

Source: [h264bsd_storage.c:501](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L501) · [h264bsd_storage.h:161](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L161)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4ca6aeee957e07bd"></a>
## `h264bsdIsNeighbourAvailable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pMb` | `@mbStorage_t` | H.264 macroblock state. † |
| `pNeighbour` | `@mbStorage_t` | H.264 macroblock state. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsNeighbourAvailable ( mbStorage_t * pMb , mbStorage_t * pNeighbour )
```

------------------------------------------------------------------------------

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

**Result:** TRUE    neighbour is available
FALSE   neighbour is not available

------------------------------------------------------------------------------

**Call shape [`h264bsdIsNeighbourAvailable`](../video.lm2#L1771):**

```lm2
video\h264bsd\h264bsdIsNeighbourAvailable(input_pMb input_pNeighbour)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-370)

Source: [h264bsd_neighbour.c:348](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L348) · [h264bsd_neighbour.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4f267c23a1fa8cd7"></a>
## `h264bsdIsStartOfPicture`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdIsStartOfPicture ( storage_t * pStorage )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_TRUE        new picture is starting
HANTRO_FALSE       not starting

------------------------------------------------------------------------------

**Call shape [`h264bsdIsStartOfPicture`](../video.lm2#L1813):**

```lm2
video\h264bsd\h264bsdIsStartOfPicture(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-486)

Source: [h264bsd_storage.c:463](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L463) · [h264bsd_storage.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_d0a5348bd356ca82"></a>
## `h264bsdMarkDecRefPic`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK   success
HANTRO_NOK  failure

------------------------------------------------------------------------------

**Call shape [`h264bsdMarkDecRefPic`](../video.lm2#L223):**

```lm2
video\h264bsd\h264bsdMarkDecRefPic(input_dpb input_mark input_image input_frameNum input_picOrderCnt input_isIdr input_picId input_numErrMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-629)

Source: [h264bsd_dpb.c:596](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L596) · [h264bsd_dpb.h:130](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdMarkDecRefPic](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)


<a id="method-capi_4def623b1bb73491"></a>
## `h264bsdMarkSliceCorrupted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `firstMbInSlice` | `u32` | Address of the first macroblock in the slice being marked corrupted. † |

```c
void h264bsdMarkSliceCorrupted ( storage_t * pStorage , u32 firstMbInSlice )
```

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdMarkSliceCorrupted`](../video.lm2#L795):**

```lm2
video\h264bsd\h264bsdMarkSliceCorrupted(input_pStorage input_firstMbInSlice)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_slice_data.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=en#line-298)

Source: [h264bsd_slice_data.c:275](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L275) · [h264bsd_slice_data.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_18db15f107ca08ac"></a>
## `h264bsdMatrixCoefficients`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdMatrixCoefficients ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdMatrixCoefficients

Functional description:
Get value of matrix_coefficients received in the VUI data

Inputs:
pStorage    pointer to storage structure

Outputs:
value of matrix_coefficients if received
2   otherwise (this is the default value)

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdMatrixCoefficients`](../video.lm2#L1819):**

```lm2
video\h264bsd\h264bsdMatrixCoefficients(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-928)

Source: [h264bsd_decoder.c:912](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L912) · [h264bsd_decoder.h:77](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdMatrixCoefficients](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)


<a id="method-capi_a460881b55ccd7a0"></a>
## `h264bsdMbPartPredMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `mbPartPredMode_e`.

```c
mbPartPredMode_e h264bsdMbPartPredMode ( mbType_e mbType )
```

------------------------------------------------------------------------------

Function: h264bsdMbPartPredMode

Functional description:
Returns the prediction mode of a macroblock type

------------------------------------------------------------------------------

**Native result:** `mbPartPredMode_e`.

**Call shape [`h264bsdMbPartPredMode`](../video.lm2#L180):**

```lm2
video\h264bsd\h264bsdMbPartPredMode(input_mbType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-254)

Source: [h264bsd_macroblock_layer.c:245](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L245) · [h264bsd_macroblock_layer.h:206](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L206)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2e010c3bc7e85ca7"></a>
## `h264bsdMoreRbspData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdMoreRbspData ( strmData_t * strmData )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_TRUE    there is more data
HANTRO_FALSE   no more data

------------------------------------------------------------------------------

**Call shape [`h264bsdMoreRbspData`](../video.lm2#L1928):**

```lm2
video\h264bsd\h264bsdMoreRbspData(input_strmData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_util.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-172)

Source: [h264bsd_util.c:150](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L150) · [h264bsd_util.h:172](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7077fa7d821a036d"></a>
## `h264bsdNeighbour4x4BlockA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `@const_neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockA ( u32 blockIndex )
```

------------------------------------------------------------------------------

Function: h264bsdNeighbour4x4BlockA

Functional description:
Get left neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockA`](../video.lm2#L2050):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockA(input_blockIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-242)

Source: [h264bsd_neighbour.c:224](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L224) · [h264bsd_neighbour.h:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_441e5a3b61c0859f"></a>
## `h264bsdNeighbour4x4BlockB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `@const_neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockB ( u32 blockIndex )
```

------------------------------------------------------------------------------

Function: h264bsdNeighbour4x4BlockB

Functional description:
Get above neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockB`](../video.lm2#L2058):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockB(input_blockIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-273)

Source: [h264bsd_neighbour.c:255](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L255) · [h264bsd_neighbour.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_da7708e07403da08"></a>
## `h264bsdNeighbour4x4BlockC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `@const_neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockC ( u32 blockIndex )
```

------------------------------------------------------------------------------

Function: h264bsdNeighbour4x4BlockC

Functional description:
Get above-right  neighbour of the block. Function returns pointer
to the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockC`](../video.lm2#L2066):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockC(input_blockIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-304)

Source: [h264bsd_neighbour.c:286](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L286) · [h264bsd_neighbour.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L75)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_7d5e1c50547e4214"></a>
## `h264bsdNeighbour4x4BlockD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blockIndex` | `u32` | Index of the current 4×4 block for locating the requested neighbour. † |

**LMX result type:** `@const_neighbour_t`.

```c
const neighbour_t * h264bsdNeighbour4x4BlockD ( u32 blockIndex )
```

------------------------------------------------------------------------------

Function: h264bsdNeighbour4x4BlockD

Functional description:
Get above-left neighbour of the block. Function returns pointer to
the table defined in the beginning of the file.

Inputs:
blockIndex  indicates the block whose neighbours are wanted

Outputs:

**Result:** pointer to neighbour structure

------------------------------------------------------------------------------

**Call shape [`h264bsdNeighbour4x4BlockD`](../video.lm2#L2074):**

```lm2
video\h264bsd\h264bsdNeighbour4x4BlockD(input_blockIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_neighbour.c:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=en#line-335)

Source: [h264bsd_neighbour.c:317](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L317) · [h264bsd_neighbour.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_5126d8296006af97"></a>
## `h264bsdNextMbAddress`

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

------------------------------------------------------------------------------

5.4  Function: h264bsdNextMbAddress

Functional description:
Get address of the next macroblock in the current slice group.

Inputs:
pSliceGroupMap      slice group for each macroblock
picSizeInMbs        size of the picture
currMbAddr          where to start

Outputs:
none

**Result:** address of the next macroblock
0   if none of the following macroblocks belong to same slice
group as currMbAddr

------------------------------------------------------------------------------

**Call shape [`h264bsdNextMbAddress`](../video.lm2#L1287):**

```lm2
video\h264bsd\h264bsdNextMbAddress(input_pSliceGroupMap input_picSizeInMbs input_currMbAddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_util.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-219)

Source: [h264bsd_util.c:197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L197) · [h264bsd_util.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c063a63c80af8cae"></a>
## `h264bsdNextOutputPicture`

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

------------------------------------------------------------------------------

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

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPicture`](../video.lm2#L738):**

```lm2
video\h264bsd\h264bsdNextOutputPicture(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-599)

Source: [h264bsd_decoder.c:577](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L577) · [h264bsd_decoder.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)


<a id="method-capi_bf0a65bd2bc1c67e"></a>
## `h264bsdNextOutputPictureBGRA`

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

------------------------------------------------------------------------------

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

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureBGRA`](../video.lm2#L698):**

```lm2
video\h264bsd\h264bsdNextOutputPictureBGRA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-690)

Source: [h264bsd_decoder.c:668](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L668) · [h264bsd_decoder.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)


<a id="method-capi_f7978bacba2f298c"></a>
## `h264bsdNextOutputPictureRGBA`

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

------------------------------------------------------------------------------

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

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureRGBA`](../video.lm2#L709):**

```lm2
video\h264bsd\h264bsdNextOutputPictureRGBA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-648)

Source: [h264bsd_decoder.c:626](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L626) · [h264bsd_decoder.h:70](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)


<a id="method-capi_15de9c4d105ffd52"></a>
## `h264bsdNextOutputPictureYCbCrA`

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

------------------------------------------------------------------------------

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

**Result:** pointer to the picture data
NULL if no pictures available for display

------------------------------------------------------------------------------

**Call shape [`h264bsdNextOutputPictureYCbCrA`](../video.lm2#L720):**

```lm2
video\h264bsd\h264bsdNextOutputPictureYCbCrA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-732)

Source: [h264bsd_decoder.c:710](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L710) · [h264bsd_decoder.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdNextOutputPictureYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)


<a id="method-capi_8c122af9a1d95035"></a>
## `h264bsdNumMbPart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdNumMbPart ( mbType_e mbType )
```

------------------------------------------------------------------------------

Function: h264bsdNumMbPart

Functional description:
Returns the amount of macroblock partitions in a macroblock type

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdNumMbPart`](../video.lm2#L190):**

```lm2
video\h264bsd\h264bsdNumMbPart(input_mbType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-282)

Source: [h264bsd_macroblock_layer.c:273](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L273) · [h264bsd_macroblock_layer.h:195](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_4d9d9dcc53e87aab"></a>
## `h264bsdNumSubMbPart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `subMbType` | `subMbType_e` | Coded sub-macroblock type determining its partitions and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdNumSubMbPart ( subMbType_e subMbType )
```

------------------------------------------------------------------------------

Function: h264bsdNumSubMbPart

Functional description:
Returns the amount of sub-partitions in a sub-macroblock type

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdNumSubMbPart`](../video.lm2#L2027):**

```lm2
video\h264bsd\h264bsdNumSubMbPart(input_subMbType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-318)

Source: [h264bsd_macroblock_layer.c:309](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L309) · [h264bsd_macroblock_layer.h:196](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L196)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_286216f5492e4d39"></a>
## `h264bsdPicHeight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPicHeight ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdPicHeight

Functional description:
Get height of the picture in macroblocks

Inputs:
pStorage    pointer to storage data structure

Outputs:
none

**Result:** picture width
0 if parameters sets not yet activated

------------------------------------------------------------------------------

**Call shape [`h264bsdPicHeight`](../video.lm2#L1827):**

```lm2
video\h264bsd\h264bsdPicHeight(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-806)

Source: [h264bsd_decoder.c:787](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L787) · [h264bsd_decoder.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPicHeight](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)


<a id="method-capi_6d5be7998ad2af01"></a>
## `h264bsdPicWidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPicWidth ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdPicWidth

Functional description:
Get width of the picture in macroblocks

Inputs:
pStorage    pointer to storage data structure

Outputs:
none

**Result:** picture width
0 if parameters sets not yet activated

------------------------------------------------------------------------------

**Call shape [`h264bsdPicWidth`](../video.lm2#L1835):**

```lm2
video\h264bsd\h264bsdPicWidth(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-771)

Source: [h264bsd_decoder.c:752](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L752) · [h264bsd_decoder.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPicWidth](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)


<a id="method-capi_dc0ed52d2cdfae7c"></a>
## `h264bsdPredModeIntra16x16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbType` | `mbType_e` | Coded macroblock type determining partitioning and prediction mode. † |

**LMX result type:** `u32`.

```c
u32 h264bsdPredModeIntra16x16 ( mbType_e mbType )
```

------------------------------------------------------------------------------

Function: h264bsdPredModeIntra16x16

Functional description:
Returns the prediction mode for intra 16x16 macroblock.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdPredModeIntra16x16`](../video.lm2#L196):**

```lm2
video\h264bsd\h264bsdPredModeIntra16x16(input_mbType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-919)

Source: [h264bsd_macroblock_layer.c:910](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L910) · [h264bsd_macroblock_layer.h:204](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L204)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e25035e4e205a74f"></a>
## `h264bsdPredictSamples`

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

------------------------------------------------------------------------------

Function: h264bsdPredictSamples

Functional description:
This function reconstructs a prediction for a macroblock partition.
The prediction is either copied or interpolated using the reference
frame and the motion vector. Both luminance and chrominance parts are
predicted. The prediction is stored in given macroblock array (data).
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

**Native result:** `void`.

**Call shape [`h264bsdPredictSamples`](../video.lm2#L1313):**

```lm2
video\h264bsd\h264bsdPredictSamples(input_data input_mv input_refPic input_xA input_yA input_partX input_partY input_partWidth input_partHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_reconstruct.c:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=en#line-1818)

Source: [h264bsd_reconstruct.c:1793](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1793) · [h264bsd_reconstruct.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdPredictSamples](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)


<a id="method-capi_7601d609de7ec625"></a>
## `h264bsdProcessBlock`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK       success
HANTRO_NOK      processed data not in valid range [-512, 511]

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessBlock`](../video.lm2#L351):**

```lm2
video\h264bsd\h264bsdProcessBlock(input_data input_qp input_skip input_coeffMap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_transform.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-97)

Source: [h264bsd_transform.c:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L73) · [h264bsd_transform.h:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L50)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_3d41c472e7d9f2f5"></a>
## `h264bsdProcessChromaDc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@i32` | In/out transform coefficients replaced by inverse-scaled and transformed residual data. † |
| `qp` | `u32` | Quantization parameter used for inverse scaling of the residual coefficients. † |

```c
void h264bsdProcessChromaDc ( i32 * data , u32 qp )
```

------------------------------------------------------------------------------

Function: h264bsdProcessChromaDc

Functional description:
Function performs inverse transform and inverse scaling for a
chroma DC coefficients block

Inputs:
data            pointer to data to be processed
qp              quantization parameter

Outputs:
data            processed data

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessChromaDc`](../video.lm2#L324):**

```lm2
video\h264bsd\h264bsdProcessChromaDc(input_data input_qp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_transform.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-359)

Source: [h264bsd_transform.c:340](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L340) · [h264bsd_transform.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_c41a555846e8967f"></a>
## `h264bsdProcessLumaDc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@i32` | In/out transform coefficients replaced by inverse-scaled and transformed residual data. † |
| `qp` | `u32` | Quantization parameter used for inverse scaling of the residual coefficients. † |

```c
void h264bsdProcessLumaDc ( i32 * data , u32 qp )
```

------------------------------------------------------------------------------

Function: h264bsdProcessLumaDc

Functional description:
Function performs inverse zig-zag scan, inverse transform and
inverse scaling for a luma DC coefficients block

Inputs:
data            pointer to data to be processed
qp              quantization parameter

Outputs:
data            processed data

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdProcessLumaDc`](../video.lm2#L332):**

```lm2
video\h264bsd\h264bsdProcessLumaDc(input_data input_qp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_transform.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=en#line-255)

Source: [h264bsd_transform.c:236](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L236) · [h264bsd_transform.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_615725e872c3fa2a"></a>
## `h264bsdProfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdProfile ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdProfile

Functional description:
Get profile information from active SPS

Inputs:
pStorage    pointer to storage structure

Outputs:
profile   current profile

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdProfile`](../video.lm2#L1841):**

```lm2
video\h264bsd\h264bsdProfile(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1084)

Source: [h264bsd_decoder.c:1070](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1070) · [h264bsd_decoder.h:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdProfile](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)


<a id="method-capi_caa7d5da9a81d948"></a>
## `h264bsdRbspTrailingBits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdRbspTrailingBits ( strmData_t * strmData )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK      RBSP trailing bits found
HANTRO_NOK     otherwise

------------------------------------------------------------------------------

**Call shape [`h264bsdRbspTrailingBits`](../video.lm2#L1936):**

```lm2
video\h264bsd\h264bsdRbspTrailingBits(input_strmData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_util.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-124)

Source: [h264bsd_util.c:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L102) · [h264bsd_util.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_72f3c6d65475bb8e"></a>
## `h264bsdReorderRefPicList`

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

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK      success
HANTRO_NOK     if non-existing pictures referred to in the
reordering commands

------------------------------------------------------------------------------

**Call shape [`h264bsdReorderRefPicList`](../video.lm2#L242):**

```lm2
video\h264bsd\h264bsdReorderRefPicList(input_dpb input_order input_currFrameNum input_numRefIdxActive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-225)

Source: [h264bsd_dpb.c:199](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L199) · [h264bsd_dpb.h:124](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdReorderRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)


<a id="method-capi_c1d16e32da79d3d5"></a>
## `h264bsdResetDpb`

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

------------------------------------------------------------------------------

Function: h264bsdResetDpb

Functional description:
Function to reset DPB. This function should be called when an IDR
slice (other than the first) activates new sequence parameter set.
Function calls h264bsdFreeDpb to free old allocated memories and
h264bsdInitDpb to re-initialize the DPB. Same inputs, outputs and
returns as for h264bsdInitDpb.

------------------------------------------------------------------------------

**Native result:** `u32`.

**Call shape [`h264bsdResetDpb`](../video.lm2#L311):**

```lm2
video\h264bsd\h264bsdResetDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_dpb.c:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=en#line-1061)

Source: [h264bsd_dpb.c:1048](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1048) · [h264bsd_dpb.h:110](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdResetDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)


<a id="method-capi_6045a21513f85652"></a>
## `h264bsdResetStorage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdResetStorage ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdResetStorage

Functional description:
Reset contents of the storage. This should be called before
processing of new image is started.

Inputs:
pStorage    pointer to storage structure

Outputs:
none

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdResetStorage`](../video.lm2#L1885):**

```lm2
video\h264bsd\h264bsdResetStorage(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-441)

Source: [h264bsd_storage.c:421](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L421) · [h264bsd_storage.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_183b82f896aae20d"></a>
## `h264bsdSampleAspectRatio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `sarWidth` | `@u32` | Receives the horizontal component of the sample-aspect-ratio pair. † |
| `sarHeight` | `@u32` | Receives the vertical component of the sample-aspect-ratio pair. † |

```c
void h264bsdSampleAspectRatio ( storage_t * pStorage , u32 * sarWidth , u32 * sarHeight )
```

------------------------------------------------------------------------------

Function: h264bsdSampleAspectRatio

Functional description:
Get aspect ratio received in the VUI data

Inputs:
pStorage    pointer to storage structure

Outputs:
sarWidth    sample aspect ratio height
sarHeight   sample aspect ratio width

------------------------------------------------------------------------------

**Native result:** `void`.

**Call shape [`h264bsdSampleAspectRatio`](../video.lm2#L679):**

```lm2
video\h264bsd\h264bsdSampleAspectRatio(input_pStorage input_sarWidth input_sarHeight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-1019)

Source: [h264bsd_decoder.c:1003](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1003) · [h264bsd_decoder.h:80](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdSampleAspectRatio](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)


<a id="method-capi_01bb584f85f220df"></a>
## `h264bsdSetCurrImageMbPointers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |

```c
void h264bsdSetCurrImageMbPointers ( image_t * image , u32 mbNum )
```

------------------------------------------------------------------------------

5.5  Function: h264bsdSetCurrImageMbPointers

Functional description:
Set luma and chroma pointers in image_t for current MB

Inputs:
image       Current image
mbNum       number of current MB

Outputs:
none

**Result:** none
------------------------------------------------------------------------------

**Call shape [`h264bsdSetCurrImageMbPointers`](../video.lm2#L404):**

```lm2
video\h264bsd\h264bsdSetCurrImageMbPointers(input_image input_mbNum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_util.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=en#line-265)

Source: [h264bsd_util.c:248](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L248) · [h264bsd_util.h:176](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_8e743eec98933d86"></a>
## `h264bsdShowBits32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStrmData` | `@strmData_t` | H.264 bitstream reader state and current bit position. † |

**LMX result type:** `u32`.

```c
u32 h264bsdShowBits32 ( strmData_t * pStrmData )
```

------------------------------------------------------------------------------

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

**Result:** bits read from stream

------------------------------------------------------------------------------

**Call shape [`h264bsdShowBits32`](../video.lm2#L1916):**

```lm2
video\h264bsd\h264bsdShowBits32(input_pStrmData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_stream.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=en#line-116)

Source: [h264bsd_stream.c:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L94) · [h264bsd_stream.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L61)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_f9ff8ff378b7025d"></a>
## `h264bsdShutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

```c
void h264bsdShutdown ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdShutdown

Functional description:
Shutdown a decoder instance. Function frees all the memories
allocated for the decoder instance.

Inputs:
pStorage    pointer to storage data structure

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdShutdown`](../video.lm2#L1892):**

```lm2
video\h264bsd\h264bsdShutdown(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-534)

Source: [h264bsd_decoder.c:517](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L517) · [h264bsd_decoder.h:67](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdShutdown](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)


<a id="method-capi_4c539e78770fd624"></a>
## `h264bsdStorePicParamSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `pPicParamSet` | `@picParamSet_t` | H.264 picture parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdStorePicParamSet ( storage_t * pStorage , picParamSet_t * pPicParamSet )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK                success
MEMORY_ALLOCATION_ERROR  failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdStorePicParamSet`](../video.lm2#L650):**

```lm2
video\h264bsd\h264bsdStorePicParamSet(input_pStorage input_pPicParamSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-210)

Source: [h264bsd_storage.c:188](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L188) · [h264bsd_storage.h:163](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L163)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_09fdf163378b50fa"></a>
## `h264bsdStoreSeqParamSet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |
| `pSeqParamSet` | `@seqParamSet_t` | H.264 sequence parameter set. † |

**LMX result type:** `u32`.

```c
u32 h264bsdStoreSeqParamSet ( storage_t * pStorage , seqParamSet_t * pSeqParamSet )
```

------------------------------------------------------------------------------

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

**Result:** HANTRO_OK                success
MEMORY_ALLOCATION_ERROR  failure in memory allocation

------------------------------------------------------------------------------

**Call shape [`h264bsdStoreSeqParamSet`](../video.lm2#L665):**

```lm2
video\h264bsd\h264bsdStoreSeqParamSet(input_pStorage input_pSeqParamSet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-127)

Source: [h264bsd_storage.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L104) · [h264bsd_storage.h:162](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L162)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_e48290d94100ed56"></a>
## `h264bsdSubMbPartMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `subMbType` | `subMbType_e` | Coded sub-macroblock type determining its partitions and prediction mode. † |

**LMX result type:** `subMbPartMode_e`.

```c
subMbPartMode_e h264bsdSubMbPartMode ( subMbType_e subMbType )
```

------------------------------------------------------------------------------

Function: h264bsdSubMbPartMode

Functional description:
Returns the macroblock's sub-partition mode.

------------------------------------------------------------------------------

**Native result:** `subMbPartMode_e`.

**Call shape [`h264bsdSubMbPartMode`](../video.lm2#L2017):**

```lm2
video\h264bsd\h264bsdSubMbPartMode(input_subMbType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_macroblock_layer.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=en#line-1433)

Source: [h264bsd_macroblock_layer.c:1424](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L1424) · [h264bsd_macroblock_layer.h:198](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_88a711d626c8030a"></a>
## `h264bsdValidParamSets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdValidParamSets ( storage_t * pStorage )
```

------------------------------------------------------------------------------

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

**Native result:** `u32`.

**Call shape [`h264bsdValidParamSets`](../video.lm2#L1847):**

```lm2
video\h264bsd\h264bsdValidParamSets(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_storage.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=en#line-863)

Source: [h264bsd_storage.c:843](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L843) · [h264bsd_storage.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_2dfffe7cd461e528"></a>
## `h264bsdVideoRange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStorage` | `@storage_t` | H.264 decoder state shared by the current picture and bitstream processing. † |

**LMX result type:** `u32`.

```c
u32 h264bsdVideoRange ( storage_t * pStorage )
```

------------------------------------------------------------------------------

Function: h264bsdVideoRange

Functional description:
Get value of video_full_range_flag received in the VUI data.

Inputs:
pStorage    pointer to storage structure

**Result:** 1   video_full_range_flag received and value is 1
0   otherwise

------------------------------------------------------------------------------

**Call shape [`h264bsdVideoRange`](../video.lm2#L1855):**

```lm2
video\h264bsd\h264bsdVideoRange(input_pStorage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_decoder.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=en#line-893)

Source: [h264bsd_decoder.c:877](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L877) · [h264bsd_decoder.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd: h264bsdVideoRange](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)


<a id="method-capi_d31a2e527fceba26"></a>
## `h264bsdWriteMacroblock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `data` | `@u8` | Reconstructed macroblock sample array to copy into the output picture. † |

```c
void h264bsdWriteMacroblock ( image_t * image , u8 * data )
```

------------------------------------------------------------------------------

Function: h264bsdWriteMacroblock

Functional description:
Write one macroblock into the image. Both luma and chroma
components will be written at the same time.

Inputs:
data    pointer to macroblock data to be written, 256 values for
luma followed by 64 values for both chroma components

Outputs:
image   pointer to the image where the macroblock will be written

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdWriteMacroblock`](../video.lm2#L375):**

```lm2
video\h264bsd\h264bsdWriteMacroblock(input_image input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_image.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-81)

Source: [h264bsd_image.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L61) · [h264bsd_image.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L61)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)


<a id="method-capi_15865c2a605ca3ba"></a>
## `h264bsdWriteOutputBlocks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `image` | `@image_t` | Decoded H.264 image planes and dimensions. † |
| `mbNum` | `u32` | Index of the current macroblock in picture raster order. † |
| `data` | `@u8` | Reconstructed macroblock sample array to copy into the output picture. † |
| `residual` | `i32_array_array_16` | Residual transform blocks added to the predicted sample values. † |

```c
void h264bsdWriteOutputBlocks ( image_t * image , u32 mbNum , u8 * data , i32 residual [ ] [ 16 ] )
```

------------------------------------------------------------------------------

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

**Result:** none

------------------------------------------------------------------------------

**Call shape [`h264bsdWriteOutputBlocks`](../video.lm2#L421):**

```lm2
video\h264bsd\h264bsdWriteOutputBlocks(input_image input_mbNum input_data input_residual)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [h264bsd_image.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=en#line-172)

Source: [h264bsd_image.c:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L147) · [h264bsd_image.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Video Coding](https://en.wikipedia.org/wiki/Advanced_Video_Coding) · [Repository: h264bsd](https://github.com/oneam/h264bsd)
